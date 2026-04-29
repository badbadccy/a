
from fastapi import FastAPI, UploadFile
from worker.tasks import process_image_task

app = FastAPI()

@app.post("/upload")
async def upload(file: UploadFile):
    content = await file.read()
    task = process_image_task.delay(content)
    return {"task_id": task.id}
