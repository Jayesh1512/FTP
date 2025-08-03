from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse
from config import SHARED_DIR
from utils.file_utils import is_text_file, guess_type
from pathlib import Path
import os

router = APIRouter()

@router.get("/api/files")
async def get_file_list():
    if not SHARED_DIR.exists():
        return JSONResponse(content=[])
    files = sorted(os.listdir(SHARED_DIR))
    return JSONResponse(content=files)

@router.get("/view/{filename}", response_class=HTMLResponse)
async def view_file(filename: str):
    file_path = SHARED_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")

    if is_text_file(filename):
        content = file_path.read_text(encoding="utf-8", errors="ignore")
        return f"""
        <h2>📄 Viewing: {filename}</h2>
        <pre style='white-space: pre-wrap; background:#f5f5f5; padding:1em; border-radius:8px;'>{content}</pre>
        """
    else:
        mime_type = guess_type(str(file_path))[0]
        return FileResponse(file_path, media_type=mime_type or 'application/octet-stream')

@router.get("/download/{filename}")
async def download_file(filename: str):
    file_path = SHARED_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type='application/octet-stream',
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
