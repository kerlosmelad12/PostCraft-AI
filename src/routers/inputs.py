from helper import get_settings,Settings
from fastapi import APIRouter,Depends,HTTPException,Request,UploadFile
from fastapi.responses import JSONResponse
from .schema.input import UserInput
from controllers.ProcessController import ProcessController
from controllers.LLMController import LLMController
from models.Enums.ResponseEnums import ResponseEnums

input=APIRouter(
    prefix="/PostCraft",
     tags=['api_v1','input']
  
)




@input.post("/input/text-link")
async def upload_text_link( user_input: UserInput, request:Request ,app_settings: Settings = Depends(get_settings)):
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

    process_controller = ProcessController()

    if has_text:
        is_processed, result = process_controller.process_text(user_input.input_value)
        if not is_processed or not result:
            return JSONResponse(
                status_code=400,
                content={
                    "success": False,
                    "error": result or "Invalid text input.",
                },
            )

        input_hash = process_controller.generate_hash_inputid(result)
        return {
            "success": True,
            "input_type": "text",
            "processed_text": result,
            "input_hash": input_hash,
        }

    is_safe, page_text = await process_controller.process_link(url=user_input.url)
    if not is_safe:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": page_text,
            },
        )

    if page_text is None or not page_text.strip():
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": ResponseEnums.NO_DATA_Processed.value,
            },
        )

    llm_controller: LLMController = request.app.state.llm_client

    summary = await llm_controller.summarize_link_groq( page_text=page_text )

    if not summary:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": ResponseEnums.PROBLEM_SUMMERY_MODEL.value,
            },
        )

    input_hash = process_controller.generate_hash_inputid(summary)
    return {
        "success": True,
        "input_type": "link",
        "processed_text": summary,
        "input_hash": input_hash,
    }



@input.post("/input/audio")
async def upload_audio(audio_file: UploadFile , request: Request , app_settings: Settings = Depends(get_settings),):

    if not audio_file.filename:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": ResponseEnums.PROBLEM_UPLOAD_AUDIO.value,
            },
        )

    content: bytes = await audio_file.read()
    total_bytes = len(content)

    process_controller = ProcessController()
    isvalid, result = process_controller.process_sound(
        filename=audio_file.filename,
        size_bytes=total_bytes,
        content=content,
    )

    if not isvalid:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": result,
            },
        )

    llm_controller: LLMController = request.app.state.llm_client
    transcribe = await llm_controller.transcribe_audio_groq(file_path=result)

    if not transcribe:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": ResponseEnums.NO_DATA_Processed.value,
            },
        )

    input_hash = process_controller.generate_hash_inputid(text=transcribe)

    return JSONResponse(
        content={
            "success": True,
            "input_type": "audio",
            "input_hash": input_hash,
            "filename": audio_file.filename,
            "audio_path": str(result),
            "transcribe": transcribe,
        }
    )