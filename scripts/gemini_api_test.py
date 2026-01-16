import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()  # .envファイルから環境変数を読み込む

try:
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
except KeyError:
    print("Error: GEMINI_API_KEY environment variable not set.")
    exit()

for m in genai.list_models():
    if "generateContent" in m.supported_generation_methods:
        print(m.name)
