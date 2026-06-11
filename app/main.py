from fastapi import FastAPI
# from app.api.chat_api import router as chat_router
from app.api.table_api import router as schema_router
from app.services.table_service import TableService
from app.database.sqlite_init import initialize_sqlite

app = FastAPI()

initialize_sqlite()

# Load all DB tables only once
TableService.load_table_cache()

# app.include_router(chat_router)
app.include_router(schema_router)
