# from services.chatbot_service import ChatbotService
# from services.text_to_speech_service import TextToSpeechService


# class StreamProcessor:

#     def __init__(self):

#         self.chatbot = ChatbotService()
#         self.tts = TextToSpeechService()

#     def process_text(self, text: str):

#         # AI processing
#         answer = self.chatbot.process_query(text)

#         # TTS conversion
#         audio_path = self.tts.convert(answer["answer"])

#         return {
#             "text": answer["answer"],
#             "audio": audio_path
#         }