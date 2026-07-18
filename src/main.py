from fastapi import FastAPI

from src.admin import setup_admin
from src.core.config import settings

app = FastAPI(
    title=settings.project_name,
)

setup_admin(app)
