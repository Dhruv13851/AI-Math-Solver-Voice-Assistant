import os
from uuid import uuid4


class FileUtils:

    UPLOAD_DIR = "uploads"

    @staticmethod
    def save_audio_file(file):

        os.makedirs(
            FileUtils.UPLOAD_DIR,
            exist_ok=True
        )

        filename = f"{uuid4()}.wav"

        path = os.path.join(
            FileUtils.UPLOAD_DIR,
            filename
        )

        with open(path, "wb") as buffer:
            buffer.write(
                file.file.read()
            )

        return path