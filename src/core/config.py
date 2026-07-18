from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    project_name: str = "Newsjall"
    database_url: str = "TODO"


settings = Settings()
