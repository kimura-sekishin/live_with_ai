# Google Gemini APIキーとモデル名の設定

このプロジェクトでは、AIによるコメント生成機能にGoogle Gemini APIを利用します。以下の手順に従ってAPIキーとモデル名を取得・設定してください。

## 1. APIキーの取得

1.  [Google AI Studio](https://aistudio.google.com/app/apikey) にアクセスします。
2.  Googleアカウントでログインします。
3.  "Create API key in new project" ボタンをクリックして、新しいAPIキーを生成します。
4.  生成されたAPIキーをコピーしてください。このキーは後で使用します。

## 2. APIキーの設定

取得したAPIキーを環境変数 `GEMINI_API_KEY` に設定する必要があります。

### Windows (Command Prompt)

```cmd
set GEMINI_API_KEY="ここにあなたのAPIキーを貼り付け"
```

### Windows (PowerShell)

```powershell
$env:GEMINI_API_KEY="ここにあなたのAPIキーを貼り付け"
```

### Linux / macOS

```bash
export GEMINI_API_KEY="ここにあなたのAPIキーを貼り付け"
```

## 3. Geminiモデル名の確認と設定

利用可能なモデル名は地域やアカウントによって異なる場合があります。以下の手順で、あなたの環境で利用可能なモデル名を確認し、環境変数に設定してください。

1.  **利用可能なモデル名の確認**
    仮想環境を有効にしたターミナルで、以下のPythonスクリプトを実行してください。

    ```python
    import os
    import google.generativeai as genai
    from dotenv import load_dotenv

    load_dotenv() # .envファイルから環境変数を読み込む

    try:
        genai.configure(api_key=os.environ["GEMINI_API_KEY"])
    except KeyError:
        print("Error: GEMINI_API_KEY environment variable not set.")
        exit()

    for m in genai.list_models():
        if "generateContent" in m.supported_generation_methods:
            print(m.name)
    ```
    このスクリプトは、`generateContent` メソッドをサポートしているモデルの名前（例: `gemini-pro`, `gemini-1.5-flash` など）をリストアップします。

2.  **モデル名の設定**
    上記で確認したモデル名の中から、使用したいモデル名を環境変数 `GEMINI_MODEL_NAME` に設定してください。指定がない場合、デフォルトで `gemini-pro` が使用されます。

    ### Windows (Command Prompt)

    ```cmd
    set GEMINI_MODEL_NAME="利用したいモデル名"
    ```

    ### Windows (PowerShell)

    ```powershell
    $env:GEMINI_MODEL_NAME="利用したいモデル名"
    ```

    ### Linux / macOS

    ```bash
    export GEMINI_MODEL_NAME="利用したいモデル名"
    ```

設定後、バックエンドサーバーを起動することで、アプリケーションがGemini APIにアクセスできるようになります。
