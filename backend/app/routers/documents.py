from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_db, get_current_user
from app.models.document import Document
from app.services.audit_service import log_action
import uuid
import os

UPLOAD_DIR = "storage/documents"
os.makedirs(UPLOAD_DIR, exist_ok=True)

router = APIRouter()

@router.post("/upload/{dossier_id}")
def upload_document(
    dossier_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    filename = f"{uuid.uuid4()}_{file.filename}"
    path = os.path.join(UPLOAD_DIR, filename)

    with open(path, "wb") as f:
        f.write(file.file.read())

    document = Document(
        dossier_id=dossier_id,
        type=file.content_type,
        path=path,
        status="uploaded"
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    log_action(
        db=db,
        dossier_id=dossier_id,
        user_id=user["user_id"],
        action="DOCUMENT_UPLOADED",
        new=document.path
    )

    return {
        "id": document.id,
        "filename": file.filename,
        "status": "uploaded"
    }
