
from worker.celery_app import celery_app
import easyocr
import tempfile

reader = easyocr.Reader(['ch_sim','en'], gpu=False)

@celery_app.task
def process_image_task(image_bytes):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as f:
        f.write(image_bytes)
        path = f.name

    result = reader.readtext(path)
    text = "\n".join([r[1] for r in result])
    return text
