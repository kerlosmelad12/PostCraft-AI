from .BaseController import BaseController
from utils.process import (is_allowed_audio,is_safe_url,
                           has_meaningful_chars,normalize_text,load_groq_client,
                           transcribe_audio_groq,
                           fetch_link_text,summarize_link_groq)
from typing import Any
from models.Enums.InputEnums import Input
from models.Enums.InputEnums import LLMTasks


class ProcessController(BaseController):


    def __init__(self, input_type:str,groq_api:str=None,stt_timeout:int=None,
                 summry_timeout:int=None):
        super().__init__()
        self.input_type=input_type
        self.groq_api= groq_api if groq_api else self.settings.GROQ_API_KEY
        self.stt_timeout= stt_timeout if stt_timeout else self.settings.AUDIO_TIMEOUT_SEC
        self.summery_timeout= summry_timeout if summry_timeout else self.settings.SUMMARY_TIMEOUT_SEC

        task = (
            LLMTasks.TRANSCRIPTION
            if self.input_type == "voice"
            else LLMTasks.SUMMARY
        )

        self.client = load_groq_client(
            task=task,
            api_key=self.groq_api,
            summary_timeout=self.summary_timeout,
            stt_timeout=self.stt_timeout,
        )


    def _validate_link(self,link:str):
        return is_safe_url(link,settings=self.settings)

    def _validate_sound(self,filename: str , size_bytes: int):
        return is_allowed_audio(filename,size_bytes,settings=self.settings)       

    def _validate_text(self, raw_text: str):
        return has_meaningful_chars(text=raw_text,settings=self.settings)

    

    def _process_text(self,text:str):

        if self._validate_text(text):
            return normalize_text(text)[0:self.settings.INPUT_TEXT_MAX_CHARS]
        
        return None

    
    async def _process_sound(self,filename: str , size_bytes: int,
                               content: bytes):
        
        isvalid,result = self._validate_sound(filename,size_bytes)

        if isvalid:

            try:
                audio_path = self.save_audiopath(
                    filename=filename,
                    content=content,
                )

                transcript = await transcribe_audio_groq(
                    client=self.client,
                    file_path=audio_path,
                    api_key=self.groq_api,
                    model=self.settings.STT_MODEL,
                )

                if not transcript:
                    return False, "Empty transcription returned from audio."

                input_id = self.generate_hash_inputid(transcript)

                return True , {
                    "input_id": input_id,
                    "input_type": "voice",
                    "normalized_text": transcript,
                    "filename": filename,
                }
            
            except Exception as exc:
                return False, f"Sound processing failed: {exc}"

        else:
            return False,result


        
    async def _process_link(self,url: str):

        safe,result=is_safe_url(url=url)
        if safe:

            try:

                clean_text = await fetch_link_text(
                        url=url,
                        timeout_sec=self.settings.LINK_FETCH_TIMEOUT_SEC,
                        max_raw_chars= self.settings.INPUT_TEXT_MAX_CHARS


                            )

                if not clean_text:
                        return False , f"No fetched data for this {url}"


                summery_llm=await summarize_link_groq( page_text=clean_text,
                                               client=self.client,
                                               model=self.settings.SUMMARY_MODEL,
                                               max_chars=self.settings.MODEL_MAX_CHARS,                     
                                                temperature= self.settings.SUMMARY_TEMPERATURE,)

                if not summery_llm.strip():
                        return False, f"No LLM respose for this {url}"

                input_id = self.generate_hash_inputid(summery_llm)

                return True , {
                        "input_id": input_id,
                        "input_type": "Link",
                        "normalized_text": summery_llm,
                        "link": url,
                    }


            except Exception as exc:
                return False, f"Sound processing failed: {exc}"
        else:
            return False,result


    def process(self,type:str,value:Any):

        if type == Input.TEXT.value:
            return self._process_text(value)

        elif type == Input.AUDIO.value:
            return self._process_sound(value)

        elif type == Input.LINK.value:
            return self._process_link(value)

    