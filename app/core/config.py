from pydantic import model_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    is_docker: bool
    debug: bool
    database_url: str
    docker_database_url: str
    batch_size: int
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    log_format: str = "%(levelname)s - %(asctime)s - %(name)s - %(message)s | %(filename)s:%(lineno)d"
    
    class Config:
        env_file = ".env"
        extra = "allow"

    @model_validator(mode="after")
    def choose_database_url(self):
        if self.is_docker and self.docker_database_url:
            self.database_url = self.docker_database_url
        elif not self.database_url:
            raise ValueError("DATABASE_URL is not configured")
        return self


settings = Settings()
