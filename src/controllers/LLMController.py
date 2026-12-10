from pathlib import Path
from groq import AsyncGroq
from .BaseController import BaseController


class LLMController:
    def __init__(self, groq_client: AsyncGroq):
        super().__init__()
        self.groq_client = groq_client

    @classmethod
    def load_groqclient(cls, groq_api: str, llm_timeout: int) -> "LLMController":
        client = AsyncGroq(api_key=groq_api, timeout=llm_timeout)
        return cls(groq_client=client)

    async def transcribe_audio_groq( self,file_path: Path, model: str = "whisper-large-v3-turbo",
                                    language: str | None = None,) -> str | None:
        
        audio_path = Path(file_path)
        with open(audio_path, "rb") as audio_file:
            kwargs = {
                "file": (audio_path.name, audio_file.read()),
                "model": model,
                "response_format": "text",
            }
            if language:
                kwargs["language"] = language

            transcription = await self.groq_client.audio.transcriptions.create(**kwargs)

        raw_text = getattr(transcription, "text", transcription)
        if not raw_text:
            return None

        cleaned = str(raw_text).strip()
        return cleaned or None


    async def summarize_link_groq(self, page_text: str, model: str = "llama-3.3-70b-versatile",
                                  max_chars: int = 2500, max_input_chars: int = 15_000,
                                    temperature: float = 0.2) -> str | None:
        
        if not page_text or not page_text.strip():
            return None

        bounded_input = page_text.strip()[:max_input_chars]

        system_prompt = (
            "You are a precise content extractor. Summarize the provided webpage text "
            "into clear, factual bullet points and key takeaways suitable for creating "
            "social media posts. Preserve the original language of the content. "
            f"Keep the total output under {max_chars} characters. Do not invent facts."
        )

        completion = await self.groq_client.chat.completions.create(
            model=model,
            temperature=temperature,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": bounded_input},
            ],
        )

        summary = (completion.choices[0].message.content or "").strip()
        if not summary:
            return None

        return summary[:max_chars]