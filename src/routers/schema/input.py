from enum import Enum
from pydantic import BaseModel, Field
from models.Enums.InputEnums import PostPlatforms,PostLang


class UserPost(BaseModel):
    platform: PostPlatforms
    post_text: str
    hashtags: list[str] = Field(default_factory=list)


class UserInput(BaseModel):
    input_value: str =None
    url:str =None
    post_platforms: list[PostPlatforms] = Field(
        default_factory=lambda: [PostPlatforms.LINKEDIN]
    )
    post_lang: PostLang = PostLang.AR
    force: bool = False
    user_posts: list[UserPost] = Field(default_factory=list)