# aoai_transcribe

## 概要

`aoai_transcribe` は、Azure OpenAI の音声認識（文字起こし）APIを利用し、大きなMP3音声ファイルを10分ごとに分割して高精度に文字起こしするPythonスクリプトです。

## 特徴

- 大容量の音声ファイルも自動で分割し、順次文字起こし
- Azure OpenAI の最新API（gpt-4o-mini-transcribe）に対応
- 文字起こし結果を自動でファイル出力
- 『。』ごとに改行を挿入し、読みやすいテキストに整形

## 必要条件

- Python 3.8 以上 (開発環境: 3.11.9 64bit)
- Azure OpenAI サービスのAPIキーとエンドポイント
- ffmpeg（pydubの動作に必要。パスが通っていること）

## セットアップ手順

1. このリポジトリをクローンまたはダウンロード
2. 必要なPythonパッケージをインストール
	```pwsh
	pip install -r requirements.txt
	```
3. `.env` ファイルを作成し、以下の内容を記載
	```env
	AOAI_API_KEY=あなたのAzureOpenAIのAPIキー
	AOAI_TRANSCRIPTION=あなたのエンドポイントURL
	```
4. ffmpegをインストールし、パスを通す（[公式サイト](https://ffmpeg.org/download.html)参照）

## 使い方

1. 文字起こししたいMP3ファイル（例: `N氏異端審問会.mp3`）を本スクリプトと同じディレクトリに配置
2. スクリプトを実行
	```pwsh
	python aoai_transcript_chunk.py
	```
3. 文字起こし結果が `transcription_output.txt` に出力されます

## カスタマイズ

- `audio_path` を任意のファイル名に変更可能
- チャンク長（デフォルト10分）は `chunk_length_ms` で調整可能

## 注意事項

- Azure OpenAI のAPI利用には課金が発生します。ご利用の際はご注意ください。
- ffmpegが正しくインストールされていない場合、エラーになります。

## ライセンス

MIT License