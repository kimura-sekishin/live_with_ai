# live_with_ai

AIリスナーがコメントしてくれるライブ配信練習アプリです。

## 概要

ライブ配信を始めたばかりの配信者は、視聴者が少なくコメントもまばらで、モチベーションを維持するのが難しいことがあります。このアプリケーションは、そんな配信者のためにAIが視聴者の役割を果たし、配信内容に応じてリアルタイムでコメントを投稿することで、配信の練習相手となることを目的としています。

映像は配信者のローカル環境にのみ表示され、サーバーには文字起こしされたテキストのみが送信されるため、プライバシーと通信負荷に配慮した設計になっています。

## 主な機能

-   **ローカルでの映像表示**: 自身のカメラ映像をリアルタイムで確認できます。
-   **リアルタイム文字起こし**: ブラウザのWeb Speech APIを利用して、話した内容をテキストに変換します。
-   **テキストのリアルタイム送信**: 文字起こしされたテキストをサーバーへリアルタイムに送信します。
-   **AIによるコメント生成**: Google Geminiを利用して、送信されたテキスト内容に基づき、環境変数`GEMINI_MODEL_NAME`で指定されたモデル（デフォルトは`gemini-pro`）を使って視聴者らしいコメントを生成します。
-   **リアルタイムコメント表示**: AIが生成したコメントをチャット欄に表示します。

## 技術スタック

-   **フロントエンド**: HTML, JavaScript (Web Speech API)
-   **バックエンド**: Python (FastAPI)
-   **リアルタイム通信**: WebSocket
-   **音声認識 (STT)**: Web Speech API (ブラウザ機能)
-   **LLM**: Google Gemini (モデル名設定可能)

## 実行方法

1.  **前提条件**:
    -   Google ChromeなどのWeb Speech APIをサポートするブラウザ。
    -   Google AI StudioでGemini APIキーの取得（`gemini.md`を参照）。
    -   利用するGeminiモデル名を確認（`gemini.md`を参照）。

2.  **バックエンドのセットアップと実行**:

    ```bash
    # 仮想環境を作成して有効化します (推奨)
    python -m venv .venv
    source .venv/bin/activate # Linux/macOS
    .venv\Scripts\activate # Windows

    # 必要なライブラリをインストールします
    pip install -r backend/requirements.txt

    # Gemini APIキーを環境変数に設定します
    # Windows (Command Prompt)
    set GEMINI_API_KEY="YOUR_API_KEY"
    # Windows (PowerShell)
    $env:GEMINI_API_KEY="YOUR_API_KEY"
    # Linux / macOS
    export GEMINI_API_KEY="YOUR_API_KEY"

    # Geminiモデル名を環境変数に設定します（任意、デフォルトはgemini-pro）
    # 例: gemini-1.5-flash
    # Windows (Command Prompt)
    set GEMINI_MODEL_NAME="YOUR_MODEL_NAME"
    # Windows (PowerShell)
    $env:GEMINI_MODEL_NAME="YOUR_MODEL_NAME"
    # Linux / macOS
    export GEMINI_MODEL_NAME="YOUR_MODEL_NAME"

    # バックエンドサーバーを起動します
    uvicorn backend.main:app --reload
    ```

3.  **フロントエンドの起動**:
    -   Webブラウザで `frontend/index.html` ファイルを開きます。
    -   マイクへのアクセスを許可してください。
    -   "Start Streaming" ボタンを押して配信を開始します。
