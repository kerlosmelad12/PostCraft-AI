from .BaseController import BaseController
from utils.process import (is_allowed_audio,is_safe_url,
                           has_meaningful_chars,normalize_text)
from typing import Any
from models.Enums.InputEnums import Input

class ProcessController(BaseController):

    def __init__(self):
        super().__init__()


    def _validate_link(self,link:str):
        return is_safe_url(link,settings=self.settings)

    def _validate_sound(self,filename: str , size_bytes: int):
        return is_allowed_audio(filename,size_bytes,settings=self.settings)       

    def _validate_text(self, raw_text: str):
        return has_meaningful_chars(text=raw_text,settings=self.settings)

    def _process_text(self,text:str):
        if self._validate_text(text):
            return normalize_text(text)
        
        return None

    
    def _process_sound(self,filename: str , size_bytes: int):  
            if self._validate_sound(filename,size_bytes):
                pass


    def process(self,type:str,value:Any):

        if type == Input.TEXT.value:
            pass

        elif type == Input.AUDIO.value:
            pass

        elif type == Input.LINK.value:
            pass

    
    


                 
            



       

    
    



       






