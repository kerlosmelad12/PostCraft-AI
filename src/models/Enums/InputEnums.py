from enum import Enum

class Input(Enum):
    TEXT="text"
    LINK="link"
    AUDIO="audio"


class LLMTasks(Enum):
    SUMMERY= "summery"
    TRANSCAPTING= "transcription"