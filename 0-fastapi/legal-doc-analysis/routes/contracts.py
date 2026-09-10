import os.path
import uuid

from fastapi import APIRouter, UploadFile, File, HTTPException

from config import ALLOWED_EXTENSION, MAX_FILE_SIZE_MB, UPLOAD_DIR
from database import contracts_collection
from model import Contract
from service.document_parser import extract_text_from_pdf, extract_text_from_txt

router = APIRouter(prefix="/contracts", tags=["contracts"])


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSION:
        raise HTTPException(status_code=400, detail="Only .pdf and .txt is allowed")

    content = await file.read()
    size_mb = len(content) / (1024 * 1024)

    if size_mb > MAX_FILE_SIZE_MB:
        raise HTTPException(status_code=400, detail="File size exceeds, Max is 10MB")

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    unique_name = f"{uuid.uuid4().hex}{ext}"

    file_path = os.path.join(UPLOAD_DIR, unique_name)

    with open(file_path, "wb") as f:
        f.write(content)

    parsed = ""
    if ext == ".pdf":
        parsed = extract_text_from_pdf(file_path)
    else:
        parsed = extract_text_from_txt(file_path)

    contract_data = Contract(
        filename=unique_name,
        original_name=file.filename,
        text_content=parsed["text"] if isinstance(parsed, dict) else parsed,
        page_count=int(parsed["page_count"]) if isinstance(parsed, dict) else len(parsed.splitlines()),
        word_count=int(parsed["word_count"]) if isinstance(parsed, dict) else len(parsed.split())
    )

    doc = contract_data.model_dump()
    result = contracts_collection.insert_one(doc)
    contract_data.id = str(result.inserted_id)

    return {
        "message": "File uploaded and processed successfully",
        "contract": contract_data.model_dump(),
        "id": contract_data.id
    }