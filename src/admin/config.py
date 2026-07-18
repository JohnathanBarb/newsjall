from starlette_admin.auth import AuthProvider
from starlette_admin.contrib.sqla import Admin

from src.core.config import settings
from src.core.database import engine


class AuthProviderImpl(AuthProvider): ...


admin = Admin(
    engine=engine,
    title=settings.project_name,
    base_url="/admin",
    auth_provider=AuthProviderImpl(),
)
