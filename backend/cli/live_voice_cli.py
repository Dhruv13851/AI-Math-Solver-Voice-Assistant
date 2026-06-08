import tempfile
import keyboard
import numpy as np
import sounddevice as sd
import soundfile as sf

from services.speech_to_text_service import SpeechToTextService
from services.chatbot_service import ChatbotService
from services.validation_service import VADService
# from services.text_to_speech_service import TextToSpeechService


# =====================================
# CONFIG
# =====================================

SAMPLE_RATE = 16000
CHANNELS = 1

stt = SpeechToTextService()
chatbot = ChatbotService()
vad = VADService()
# tts = TextToSpeechService()

# =====================================
# RECORD AUDIO
# =====================================

def record_until_enter():
    """
    Press ENTER to start recording.
    Press ENTER again to stop recording.
    """

    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("Press ENTER to start recording...")
    keyboard.wait("enter")

    print("🎤 Recording...")
    print("Press ENTER again to stop.\n")

    recorded_chunks = []

    def callback(indata, frames, time_info, status):
        if status:
            print(status)

        recorded_chunks.append(indata.copy())

    stream = sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32",
        callback=callback
    )

    stream.start()

    keyboard.wait("enter")

    stream.stop()
    stream.close()

    print("⏹ Recording stopped")

    if not recorded_chunks:
        return None

    audio = np.concatenate(recorded_chunks, axis=0)

    return np.squeeze(audio)


# =====================================
# PROCESS AUDIO
# =====================================

def process_audio(audio):

    if audio is None:
        return

    print("🔍 Checking speech...")

    if not vad.has_speech(audio, SAMPLE_RATE):
        print("⚠️ No speech detected.\n")
        return

    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    ) as temp_file:

        sf.write(
            temp_file.name,
            audio,
            SAMPLE_RATE
        )

        print("📝 Transcribing...")

        text = stt.transcribe(
            temp_file.name
        )

    text = text.strip()

    if not text:
        print("⚠️ Could not recognize speech.\n")
        return

    print(f"\n🗣 You said:")
    print(text)

    print("\n🤖 Thinking...")

    answer = chatbot.process_query(text)

    print("\n🤖 Answer:")
    print(answer)
    
    # print("\n🔊 Speaking...")
    # tts.speak(answer)
    
    print("\n✅ Ready for next query")


# =====================================
# MAIN
# =====================================

def main():

    print("\n🎙 AI Voice Assistant Started")
    print("Press Ctrl + C anytime to exit.\n")

    try:

        while True:

            audio = record_until_enter()

            process_audio(audio)

    except KeyboardInterrupt:

        print("\n🛑 Assistant stopped.")


# =====================================
# ENTRY POINT
# =====================================

if __name__ == "__main__":
    main()