import os
import uuid

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

from ..models import User
from .deps import get_current_user

router = APIRouter()

UPLOAD_DIR = "uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}


@router.post("/image")
async def upload_image(
    file: UploadFile = File(...), current_user: User = Depends(get_current_user)
):
    # Check file extension
    extension = file.filename.split(".")[-1].lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="File type not allowed")

    # Generate unique filename
    filename = f"{uuid.uuid4()}.{extension}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    # Save file
    try:
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not save file: {str(e)}")

    # Return the URL (assuming the backend is served at the root)
    # In a real app, you might want to use a full URL or a relative path
    return {
        "msg": "Success",
        "code": 0,
        "data": {"errFiles": [], "succMap": {file.filename: f"/uploads/{filename}"}},
    }
