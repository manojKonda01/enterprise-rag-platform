from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    DateTime,
)

from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Document(Base):

    __tablename__ = "documents"


    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )


    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )


    original_filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )


    content_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )


    file_size: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    storage_path: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )


    status: Mapped[str] = mapped_column(
        String(50),
        default="UPLOADED"
    )


    uploaded_by: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )