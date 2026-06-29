from pydantic import BaseModel
from typing import List, Optional


class SchemaField(BaseModel):
    name: str
    type: str
    description: Optional[str] = None


class DatasetMetadata(BaseModel):
    platform: str
    name: str
    description: Optional[str] = None
    owner: Optional[str] = None
    fields: List[SchemaField]
