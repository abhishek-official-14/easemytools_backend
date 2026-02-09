
# from fastapi import APIRouter, UploadFile, File, Form
# from fastapi.responses import StreamingResponse
# # from controllers.compress_controller import compress_image
# from src.controllers.compress_controller import compress_image
# from PIL import Image
# import io

# router = APIRouter()

# @router.post("/compress")
# async def compress_api(
#     file: UploadFile = File(...),
#     target_kb: int = Form(50),
#     format: str = Form("JPEG")
# ):
#     img_bytes = await file.read()
#     image = Image.open(io.BytesIO(img_bytes))
#     output = compress_image(image, target_kb, format)

#     # return StreamingResponse(
#     #     output,
#     #     media_type=f"image/{format.lower()}"
#     # )


#     return StreamingResponse(
#     iter([output.getvalue()]),
#     media_type=f"image/{final_format.lower()}"
# )











from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from src.controllers.compress_controller import compress_image
from PIL import Image
import io

router = APIRouter()


@router.post("/compress")
async def compress_api(
    file: UploadFile = File(...),
    target_kb: int = Form(50),
    format: str = Form("JPEG")
):
    img_bytes = await file.read()
    image = Image.open(io.BytesIO(img_bytes))

    output, final_format = compress_image(image, target_kb, format)

    # return StreamingResponse(
    #     iter([output.getvalue()]),
    #     media_type=f"image/{final_format.lower()}"
    # )
    
    original_name = file.filename
    base_name = original_name.rsplit(".", 1)[0]

    return StreamingResponse(
    iter([output.getvalue()]),
    media_type=f"image/{final_format.lower()}",
    headers={
        "Content-Disposition":
        f'attachment; filename="{base_name}.{final_format.lower()}"'
    }
)

