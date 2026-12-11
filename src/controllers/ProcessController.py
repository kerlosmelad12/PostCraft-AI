from .BaseController import BaseController
from utils.process import (is_allowed_audio,is_safe_url,
                           has_meaningful_chars,normalize_text,
                           fetch_link_text)



class ProcessController(BaseController):


    def __init__(self):
        super().__init__()

    def _validate_link(self,link:str):
        return is_safe_url(link,settings=self.settings)

    def _validate_sound(self,filename: str , size_bytes: int):
        return is_allowed_audio(filename,size_bytes,settings=self.settings)       

    def _validate_text(self, raw_text: str):
        return has_meaningful_chars(text=raw_text,settings=self.settings)

    

    def process_text(self,text:str):
        isvalid , result = self._validate_text(text)

        if isvalid:
            
            return True,normalize_text(text)[0:self.settings.INPUT_TEXT_MAX_CHARS]
        
        return False,result

    
    def process_sound(self,filename: str , size_bytes: int,
                               content: bytes):
        
        isvalid,result = self._validate_sound(filename,size_bytes)

        if isvalid:

            try:
                audio_path = self.save_audiopath(
                    filename=filename,
                    content=content,
                )

                return True , audio_path
                
            except Exception as exc:
                return False, f"Sound processing failed: {exc}"

        else:
            return False,result


        
    async def process_link(self,url: str):

        safe,result=is_safe_url(url=url)
        if safe:

            try:

                clean_text = await fetch_link_text(
                        url=url,
                        timeout_sec=self.settings.LINK_FETCH_TIMEOUT_SEC,
                        max_raw_chars= self.settings.INPUT_TEXT_MAX_CHARS
                )

                return True , clean_text

            except Exception as exc:
                return False, f"Sound processing failed: {exc}"
            
        else:
            return False,result
