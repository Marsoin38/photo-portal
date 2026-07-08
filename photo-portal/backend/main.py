from fastapi import FastAPI, Response
from drive import list_files
import requests
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "ok"}

@app.get("/files")
def files(folder_id: str):
    return list_files(folder_id)

@app.get("/folder")
def folder(folder_id: str):
    return list_files(folder_id)

from fastapi.responses import Response
from drive import get_image

@app.get("/image")
def image(file_id: str):
    try:
        img = get_image(file_id)
        print(f"Image récupérée : {len(img)} octets")
        return Response(content=img, media_type="image/jpeg")
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": str(e)}