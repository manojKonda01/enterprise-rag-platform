import os
import shutil
import uuid

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.document import Document
from app.repositories.document_repository import DocumentRepository


class DocumentService:

    def __init__(self):
        self.repository = DocumentRepository()

    def upload_document(
        self,
        db: Session,
        file: UploadFile,
        uploaded_by: str = "system"
    ):

        os.makedirs(settings.upload_dir, exist_ok=True)

        extension = os.path.splitext(file.filename)[1]

        unique_filename = f"{uuid.uuid4()}{extension}"

        storage_path = os.path.join(
            settings.upload_dir,
            unique_filename
        )

        with open(storage_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        document = Document(
            filename=unique_filename,
            original_filename=file.filename,
            content_type=file.content_type,
            file_size=os.path.getsize(storage_path),
            storage_path=storage_path,
            status="UPLOADED",
            uploaded_by=uploaded_by,
        )

        return self.repository.create(db, document)