from starlette_admin.contrib.sqla import Admin

from src.core.config import settings

engine = None  # TODO: add


admin = Admin(
    engine=engine,
    title=settings.project_name,
    base_url="/admin",
)
