from pydantic import BaseModel


class VoiceResponse(BaseModel):

    query: str

    answer: str