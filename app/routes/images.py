from fastapi import APIRouter,UploadFile,File,HTTPException
from pathlib import Path
import shutil

router = APIRouter()

UPLOAD_DIR=Path("app/uploads")
UPLOAD_DIR.mkdir(parents=True,exist_ok=True)

ALLOWED_EXTENSIONS={".jpg",".jpeg",".png",".jfif"}

@router.post('/upload-image')
async def upload_image(file:UploadFile=File(...)):

    file_extension = Path(file.filename).suffix.lower()
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="ONLY JPG,JPEG AND PNG images are allowed"
        )
    
    file_path = UPLOAD_DIR/file.filename

    with open(file_path,'wb') as buffer:
        shutil.copyfileobj(file.file,buffer)
    
    return{
        "message":"Image Uploaded Successfully",
        "filename":file.filename,
        "saved_path":str(file_path)
    }
