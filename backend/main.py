import asyncio
import os
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

# --- Gemini Configuration ---
try:
    # Attempt to configure Gemini API
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
except KeyError:
    # Handle missing API key gracefully
    print("CRITICAL: GEMINI_API_KEY environment variable not set.")
    print("AI comment functionality will be disabled.")
    genai = None
except Exception as e:
    print(f"An unexpected error occurred during Gemini configuration: {e}")
    genai = None

# Determine Gemini model name
GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "gemini-pro")
print(f"Using Gemini model: {GEMINI_MODEL_NAME}")


async def get_llm_comment(text: str) -> str:
    """
    Generates a comment using the Gemini model based on the provided text.
    """
    if not genai:
        return "AI is currently offline."

    # The prompt for the language model
    prompt = f"""あなたはライブ配信の視聴者です。これから配信者が話す内容に対して、短い相槌や面白いコメントを返してください。コメントは1文で、フレンドリーな口調でお願いします。

配信者の発言: 「{text}」
あなたのコメント:"""

    try:
        model = genai.GenerativeModel(GEMINI_MODEL_NAME)
        # Generate content asynchronously
        response = await model.generate_content_async(prompt)
        return response.text
    except Exception as e:
        # Log errors during API call
        print(f"Error invoking Gemini model: {e}")
        return ""


# --- WebSocket Logic ---
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    Handles WebSocket connections, receiving text from the client,
    generating a comment, and sending it back.
    """
    await websocket.accept()
    print("Client connected")
    try:
        # Loop to receive messages from the client
        while True:
            # Wait for a text message from the frontend
            transcript = await websocket.receive_text()
            print(f"Received transcript: {transcript}")

            if transcript.strip():
                # Get a comment from the language model
                comment = await get_llm_comment(transcript)
                if comment:
                    print(f"LLM Comment: {comment}")
                    # Send the comment back to the frontend
                    await websocket.send_text(comment)

    except WebSocketDisconnect:
        # Handle client disconnection gracefully
        print("Client disconnected")
    except Exception as e:
        # Log any other exceptions
        print(f"An error occurred in the websocket endpoint: {e}")
