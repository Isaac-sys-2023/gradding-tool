from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

class CreatedAtMixin:
    created_at: Mapped[str] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )

class UpdatedAtMixin:
    updated_at: Mapped[str] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

class DeletedAtMixin:
    deleted_at: Mapped[str | None] = mapped_column(
        DateTime, nullable=True
    )
