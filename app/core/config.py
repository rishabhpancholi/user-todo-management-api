from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict
)

class Config(BaseSettings):
    mysql_root_password: str
    mysql_database: str
    mysql_user: str
    mysql_password: str
    mysql_host: str
    mysql_port: int
    jwt_secret_key: str

    @property
    def mysql_uri(self) -> str:
        return f"mysql+pymysql://{self.mysql_user}:{self.mysql_password}@{self.mysql_host}:{self.mysql_port}/{self.mysql_database}"

    model_config = SettingsConfigDict(env_file=".env")

api_config = Config()