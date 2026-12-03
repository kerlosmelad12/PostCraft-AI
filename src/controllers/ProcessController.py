from .BaseController import BaseController
import re 
from utils.process import (is_allowed_audio,is_safe_url,
                           has_meaningful_chars,normalize_text)

class ProcessController(BaseController):

    def __init__(self):
        super().__init__()


    def _validate_link(self,link:str):
        pass

    def _validate_sound(self,filename: str , size_bytes: int):
        pass

    def _validate_text(self, raw_text: str):
        return has_meaningful_chars(text=raw_text,settings=self.settings)




    def process_text(self,text:str):
       
       validated,result=self.validate_text(text)

       if not validated:
           return False,result
       

       

    def validate_

    

    



       






