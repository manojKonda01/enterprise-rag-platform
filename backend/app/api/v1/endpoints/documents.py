from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from app.db.dependency import get_db
from app.schemas.document import DocumentResponse
from app.services.document_service import DocumentService

router = APIRouter()

service = DocumentService()


@router.post(
    "/documents/upload",
    response_model=DocumentResponse,
)
def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    return service.upload_document(
        db=db,
        file=file,
        uploaded_by="admin",
    )