from typing import Optional

from fastapi import APIRouter, Query

from app.models.table_model import TableRequest
from app.services.table_service import TableService

router = APIRouter(
    prefix="/table",
    tags=["Table Management"]
)


@router.post("")
def create_or_update_table(request: TableRequest):

    return TableService.upsert_table(request)


@router.get("")
def get_table(
    id: Optional[int] = Query(None),
    table_name: Optional[str] = Query(None)
):

    return TableService.get(
        id=id,
        table_name=table_name
    )


@router.delete("/{id}")
def delete_table(id: int):

    return TableService.delete(id)