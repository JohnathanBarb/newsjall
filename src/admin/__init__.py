from fastapi import FastAPI

from src.admin.config import admin


def setup_admin(app: FastAPI):
    # admin.add_view()

    admin.mount_to(app)
