from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import os
import shutil
from services.analysis_service import analizar_video

app = FastAPI()

templates = Jinja2Templates(directory="templates")

UPLOAD_FOLDER = "videos"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/analizar", response_class=HTMLResponse)
async def analizar(request: Request, video: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, video.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(video.file, buffer)

    resultado = analizar_video(file_path)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "resultado": resultado
        }
    )