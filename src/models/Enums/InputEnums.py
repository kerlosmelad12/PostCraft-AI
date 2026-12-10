from enum import Enum

class Input(Enum):
    TEXT="text"
    LINK="link"
    AUDIO="audio"


class PostPlatforms(Enum):
    LINKEDIN= "linkedin"
    INSGTGRAM= "instgram"
    X= "X"


class PostLang(Enum):
    EN= "en"
    AR= "ar"
