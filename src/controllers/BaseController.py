import hashlib
import uuid
from pathlib import Path
from helper import get_settings
from fastapi import UploadFile
from models.Enums.InputEnums import Input



class BaseController:

    def __init__(self):
        self.settings = get_settings()
        self.base_dir = Path(__file__).resolve().parent.parent
        self.audio_dir = self.base_dir / "assets" / "audios"
        self.links_dir = self.base_dir / "assets" / "links"

    def generate_hash_inputid(self, text: str):
        normalized_text = " ".join(text.strip().split())
        return hashlib.sha256(normalized_text.encode("utf-8")).hexdigest()



    def detect_input_type(self,file: UploadFile=None,raw_text:str=None) :

        allowed_audio_exts=self.settings.audio_extensions

        if file is not None and file.filename:
            ext = Path(file.filename).suffix.lower()
            content_type = (file.content_type or "").lower()
            if ext in allowed_audio_exts:
                return Input.AUDIO.value
            return None

        if raw_text and raw_text.strip():
            cleaned = raw_text.strip()
            if cleaned.startswith(("http://", "https://")):
                return Input.LINK
            
            return Input.TEXT

        return None

    def save_audiopath( self, filename: str , content: bytes) :
        self.audio_dir.mkdir(parents=True, exist_ok=True)
        safe_name = Path(filename).name
        ext = Path(safe_name).suffix.lower() or ".mp3"
        unique_filename = f"{uuid.uuid4().hex}{ext}"

        file_path = self.audio_dir / unique_filename
        file_path.write_bytes(content)

        return file_path