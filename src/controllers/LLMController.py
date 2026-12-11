from pathlib import Path
from groq import AsyncGroq
from .BaseController import BaseController


class LLMController(BaseController):
    def __init__(self, groq_client: AsyncGroq):
        super().__init__()
        self.groq_client = groq_client
        self.summarize_model = self.settings.SUMMARY_MODEL
        self.stt_model = self.settings.STT_MODEL
        self.summary_max_chars = self.settings.LINK_SUMMARY_MAX_CHARS
        self.max_input_chars = self.settings.INPUT_TEXT_MAX_CHARS
        self.summary_temperature = self.settings.SUMMARY_TEMPERATURE
        self.stt_language = (self.settings.STT_LANGUAGE or "").strip() or None

    @classmethod
    def load_groqclient(cls, groq_api: str, llm_timeout: int) -> "LLMController":
        client = AsyncGroq(api_key=groq_api, timeout=llm_timeout)
        return cls(groq_client=client)

    async def transcribe_audio_groq(self, file_path: Path,model: str | None = None, 
                                    language: str | None = None,) -> str | None:
        resolved_model = model or self.stt_model
        resolved_language = language if language is not None else self.stt_language
        audio_path = Path(file_path)

        with open(audio_path, "rb") as audio_file:
            kwargs = {
                "file": (audio_path.name, audio_file.read()),
                "model": resolved_model,
                "response_format": "text",
            }
            if resolved_language:
                kwargs["language"] = resolved_language

            transcription = await self.groq_client.audio.transcriptions.create(**kwargs)

        raw_text = getattr(transcription, "text", transcription)
        if not raw_text:
            return None

        cleaned = str(raw_text).strip()
        return cleaned or None

    async def summarize_link_groq(self, page_text: str,model: str | None = None, 
                                  max_chars: int | None = None, max_input_chars: int | None = None,
        temperature: float | None = None,
    ) -> str | None:
        if not page_text or not page_text.strip():
            return None

        resolved_model = model or self.summarize_model
        resolved_max_chars = (
            max_chars if max_chars is not None else self.summary_max_chars
        )
        resolved_max_input = (
            max_input_chars if max_input_chars is not None else self.max_input_chars
        )
        resolved_temp = (
            temperature if temperature is not None else self.summary_temperature
        )

        bounded_input = page_text.strip()[:resolved_max_input]

        system_prompt = (
            "You are a precise content extractor. Summarize the provided webpage text "
            "into clear, factual bullet points and key takeaways suitable for creating "
            "social media posts. Preserve the original language of the content. "
            f"Keep the total output under {resolved_max_chars} characters. Do not invent facts."
        )

        completion = await self.groq_client.chat.completions.create(
            model=resolved_model,
            temperature=resolved_temp,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": bounded_input},
            ],
        )

        summary = (completion.choices[0].message.content or "").strip()
        if not summary:
            return None

        return summary[:resolved_max_chars]