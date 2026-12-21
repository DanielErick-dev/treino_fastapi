from datetime import datetime
from sqlalchemy.orm import Mapped, registry, mapped_column
from sqlalchemy import func

table_registry = registry()


@table_registry.mapped_as_dataclass()
class Mission:
    __tablename__ = 'missions'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    title: Mapped[str] = mapped_column(unique=True)
    reward: Mapped[float]
    difficulty: Mapped[int] = mapped_column(default=1)
    coin: Mapped[int] = mapped_column(default=1, server_default="1")
    created_at: Mapped[datetime] = mapped_column(init=False, server_default=func.now())
