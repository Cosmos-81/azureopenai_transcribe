from openai import AzureOpenAI
from dotenv import load_dotenv 
import os

def convert_text_with_aoai(input_text: str) -> str:
    """
    Azure OpenAI のテキスト変換サービスを使用して、入力テキストを整形します。

    引数:
    input_text (str): 整形する元のテキスト。
    system_prompt (str): システムプロンプト。

    戻り値:
    str: 整形されたテキスト。

    例外:
    ValueError: 必要な環境変数が設定されていない場合。
    """

    with open("sys_prompt.txt", "r", encoding="utf-8") as f:
        system_prompt = f.read()    

    # .envファイルを読み込む
    load_dotenv()

    AOAI_API_KEY = os.getenv('AOAI_API_KEY', '')
    AOAI_CHATMODEL = os.getenv('AOAI_CHATMODEL', '')

    # 環境変数をチェック
    if not AOAI_API_KEY or not AOAI_CHATMODEL:
        raise ValueError("AOAI_API_KEYまたはAOAI_CHATMODELが設定されていません")

    # Azure OpenAI クライアントを初期化
    aoai_client = AzureOpenAI(
        api_key=AOAI_API_KEY,
        api_version='2025-03-01-preview',
        azure_endpoint=AOAI_CHATMODEL
    )

    # テキスト変換を実行
    response = aoai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": input_text
            }
        ]
    )

    # 結果を返す
    content = response.choices[0].message.content
    if content is None:
        raise ValueError("No content returned from Azure OpenAI response.")
    return content


if __name__ == "__main__":

    # テスト用の入力テキストをファイルから読み込む
    with open("transcription_output.txt", "r", encoding="utf-8") as f:
        test_input_text = f.read()

    # テキスト変換を実行
    formatted_text = convert_text_with_aoai(test_input_text)
    print("Formatted Text:")
    print(formatted_text)

    # 結果をファイルに保存（既存内容を初期化して書き込む）
    with open("formatted_output.txt", "w", encoding="utf-8") as f:
        f.write(formatted_text)
