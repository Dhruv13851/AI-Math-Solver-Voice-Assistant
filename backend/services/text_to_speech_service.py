# import subprocess
# import tempfile
# import sounddevice as sd
# import soundfile as sf


# class TextToSpeechService:

#     def __init__(
#         self,
#         model_path: str = "models/en_US-lessac-medium.onnx"
#     ):
#         self.model_path = model_path

#     def speak(self, text: str) -> None:

#         if not text:
#             return

#         with tempfile.NamedTemporaryFile(
#             suffix=".wav",
#             delete=False
#         ) as temp_audio:

#             output_wav = temp_audio.name

#         command = [
#             "piper",
#             "--model",
#             self.model_path,
#             "--output_file",
#             output_wav
#         ]

#         process = subprocess.Popen(
#             command,
#             stdin=subprocess.PIPE,
#             text=True
#         )

#         process.communicate(text)

#         audio, sample_rate = sf.read(output_wav)

#         sd.play(audio, sample_rate)
#         sd.wait()