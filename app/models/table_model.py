from typing import List, Optional

from pydantic import BaseModel, Field


class ReferenceModel(BaseModel):
    table: str = Field(..., min_length=1)
    column: str = Field(..., min_length=1)


class ForeignKeyModel(BaseModel):
    column: str = Field(..., min_length=1)
    references: ReferenceModel


class TableRequest(BaseModel):
    id: Optional[int] = None
    table: str = Field(..., min_length=1)
    primaryKey: str = Field(..., min_length=1)
    foreignKeys: List[ForeignKeyModel] = Field(default_factory=list)
    relatedTables: List[str] = Field(default_factory=list)


class TableData(TableRequest):
    id: int
    columns: List[str]


class TableResponse(BaseModel):
    success: bool
    operation: str
    id: int
    table: str


class GetTableResponse(BaseModel):
    success: bool
    operation: str
    data: TableData


class GetAllTableResponse(BaseModel):
    success: bool
    operation: str
    total: int
    data: List[TableData]