from helper import get_settings,Settings
from fastapi import APIRouter,Depends,Request,HTTPException
from fastapi.responses import JSONResponse
from .schema.input import UserInput
from ..controllers.ProcessController import ProcessController
from ..controllers.LLMController import LLMController
from ..models.Enums.ResponseEnums import ResponseEnums

input=APIRouter(
    prefix="/PostCraft",
     tags=['api_v1','input']
  
)


@input.post("/input/text")
async def upload_text(user_input: UserInput,app_settings: Settings = Depends(get_settings)):
    process_controller = ProcessController(...)

    has_text = bool(user_input.input_value and user_input.input_value.strip())
    has_url = bool(user_input.url and user_input.url.strip())

    if not has_text and not has_url:
        raise HTTPException(
            status_code=400,
            detail="You must provide either input_value (text) or url (link).",
        )

    if has_text and has_url:
        raise HTTPException(
            status_code=400,
            detail="Provide either input_value or url, not both.",
        )


    if user_input.input_value:

        is_processed,result=process_controller.process_text(user_input.input_value)
        if not is_processed:
            return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": result
            },
        ) 

        input_hash= process_controller.generate_hash_inputid(result)

        return JSONResponse(
                    status_code=500,
                    content={
                        "success": True,
                        "Processed_Text": result,
                        "input_hash":input_hash
                    },
                )  


    if user_input.url:

        is_safe,result = await process_controller.process_link(url=user_input.url)

        if not is_safe:
            return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": result
            },
        )


        if result.strip() == "" or result is None:
                return JSONResponse(
                            status_code=400,
                            content={
                                "success": False,
                                "error": ResponseEnums.NO_DATA_Processed.value
                            },
                        )


        llm_controller=LLMController.load_groqclient(groq_api=app_settings.GROQ_API_KEY,
                                                     llm_timeout=app_settings.TIMEOUT_SEC)

        await llm_controller.summarize_link_groq()


        
        


    

        











@input.post("/input/text")
async def upload_text(user_input:UserInput,app_Settings:Settings=Depends(get_settings)):

    process_controller=ProcessController()

    user_inputt=user_input.input_value

    procesed_text=process_controller.process_text(user_inputt)

    if not procesed_text:
        raise ValueError(f"Enter a validetad Input Value")

    input_hashid=process_controller.generate_hash_inputid(procesed_text)


    pass






    

    








    