import os
from openai import AzureOpenAI
from dotenv import load_dotenv
from pydub import AudioSegment
import tempfile
import math

def transcribe_large_audio_with_chunking(audio_path: str) -> str:
    """
    Azure OpenAI の文字起こしサービスを使用して、大きなオーディオファイルをチャンキングして文字起こしします。

    引数:
    audio_path (str): 文字起こしするオーディオファイルのファイルパス。

    戻り値:
    str: オーディオファイルからの完全な文字起こしテキスト。

    例外:
    ValueError: 必要な環境変数が設定されていない場合。
    FileNotFoundError: FFmpegが見つからない場合など、pydubがエラーを出すことがあります。
    """

    # .envファイルを読み込む
    load_dotenv()

    AOAI_API_KEY = os.getenv('AOAI_API_KEY', '')
    AOAI_TRANSCRIPTION = os.getenv('AOAI_TRANSCRIPTION', '')

    # 環境変数をチェック
    if not AOAI_API_KEY or not AOAI_TRANSCRIPTION:
        raise ValueError("AOAI_API_KEYまたはAOAI_TRANSCRIPTIONが設定されていません")

    # Azure OpenAI クライアントを初期化
    aoai_client = AzureOpenAI(
        api_key=AOAI_API_KEY,
        api_version='2025-03-01-preview',
        azure_endpoint=AOAI_TRANSCRIPTION
    )

    # pydubで音声ファイルを読み込む
    print(f"Loading audio file: {audio_path}")
    audio = AudioSegment.from_mp3(audio_path)

    # 10分（600,000ミリ秒）ごとのチャンクに分割
    chunk_length_ms = 10 * 60 * 1000
    chunks = []
    for i in range(0, len(audio), chunk_length_ms):
        chunks.append(audio[i:i + chunk_length_ms])

    # 全ての文字起こし結果を格納するリスト
    all_transcriptions = []
    
    total_chunks = len(chunks)
    print(f"Audio split into {total_chunks} chunks.")

    # 各チャンクを処理
    for i, chunk in enumerate(chunks):
        print(f"Processing chunk {i + 1}/{total_chunks}...")

        # 一時ファイルとしてチャンクを保存
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_audio_file:
            chunk.export(temp_audio_file.name, format="mp3")
            temp_path = temp_audio_file.name

        try:
            # 一時ファイルを読み込んで文字起こし
            with open(temp_path, "rb") as audio_file:
                transcription = aoai_client.audio.transcriptions.create(
                    model="gpt-4o-mini-transcribe",
                    file=audio_file,
                    prompt="複数の話者が会話しています。適宜、改行を入れてください。",
                )
                all_transcriptions.append(transcription.text)
                print(f"Chunk {i + 1} transcribed successfully.")
        finally:
            # 一時ファイルを削除
            os.remove(temp_path)
            
    # 全ての文字起こし結果を結合
    print("All chunks processed. Combining results...")
    return " ".join(all_transcriptions)


if __name__ == "__main__":

    audio_path = "<filename>.mp3"  # 対象のMP3ファイル名に置き換えてください
    
    try:
        tc_text = transcribe_large_audio_with_chunking(audio_path)

        # 『。』で改行を入れる
        tc_text = tc_text.replace("。", "。\n")

        # tc_textの内容をコンソールに表示
        print("\n--- Transcription Result ---")
        print(tc_text)
        print("--------------------------\n")

        # tc_textの内容をファイルに書き込む
        output_filename = "transcription_output.txt"
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(tc_text)
        print(f"Transcription text has been written to '{output_filename}'")

    except FileNotFoundError:
        print(f"Error: The file '{audio_path}' was not found.")
        print("Please make sure the MP3 file is in the same directory as the script.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")