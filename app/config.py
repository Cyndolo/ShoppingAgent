from functools import lru_cache
import os
from pathlib import Path

from pydantic import BaseModel


class Settings(BaseModel):
    catalog_path: Path = Path(os.getenv("SHOPPING_AGENT_CATALOG_PATH", "data/catalog.json"))


@lru_cache
def get_settings() -> Settings:
    return Settings()
