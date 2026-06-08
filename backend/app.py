# from fastapi import FastAPI

# from services.chatbot_service import ChatbotService
# from models.request_model import ChatRequest
# from models.response_model import ChatResponse


# app = FastAPI()

# chat_service = ChatbotService()


# @app.post("/chat", response_model=ChatResponse)
# def chat(request: ChatRequest):

#     answer = chat_service.process_query(
#         request.query
#     )

#     return ChatResponse(
#         answer=str(answer)
#     )
# **********************************
from fastapi import (
    FastAPI,
    UploadFile,
    File
)
# from fastapi import FastAPI, WebSocket
# from ws.live_voice_ws import live_voice_socket

from services.chatbot_service import (
    ChatbotService
)

from services.speech_to_text_service import (
    SpeechToTextService
)

from models.request_model import (
    ChatRequest
)

from models.response_model import (
    ChatResponse
)

from models.voice_response_model import (
    VoiceResponse
)

from utils.file_utils import (
    FileUtils
)

app = FastAPI()

chat_service = ChatbotService()

stt_service = SpeechToTextService()


@app.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    answer = chat_service.process_query(
        request.query
    )

    return ChatResponse(
        answer=answer
    )


@app.post(
    "/voice-chat",
    response_model=VoiceResponse
)
def voice_chat(
    file: UploadFile = File(...)
):

    audio_path = FileUtils.save_audio_file(
        file
    )

    query = stt_service.transcribe(
        audio_path
    )

    answer = chat_service.process_query(
        query
    )

    return VoiceResponse(
        query=query,
        answer=answer
    )

# @app.websocket("/live-voice")
# async def websocket_endpoint(websocket: WebSocket):
#     await live_voice_socket(websocket)