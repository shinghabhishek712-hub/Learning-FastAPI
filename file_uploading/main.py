from fastapi .staticfiles import StaticFiles
import os 
import shutil
from fastapi import FastAPI,UploadFile,file,HTTPException

app=FastAPI()

#step-1. Ensure uploads folder exit

UPLOAD_DIR="uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

#step-2 :static file setup

#Url:Http://127.0.0.1:8080/files/<Filmname>

app.mount("/files",StaticFiles(directory=UPLOAD_DIR),name="files")

@app.post("/upload")
def upload_file(file:upload_file):
    filename=file.filename
    file_path=os.path.join(UploadFile,filename)

    if not filename:
        raise HTTPException(status_code=400, detail="file not selected")

    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)

        return{
            "message":"file upload successfully",
            "filename":filename,
            "file_url":f"http://127.0.0.1.8000/files/{filename}"
        }

#step 4 Get file Url Api

@app.get("files/{filename}")
def get_file(filename:str):
    file_path=os.path.join(UPLOAD_DIR,filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404,detail="file not found")

    return{
        "file_url":"http://127.0.0.1.8000/files/{filename}"

    }

@app.get("/")
def home():
    return{
        "message":"file uploaded api running"
    }
    

