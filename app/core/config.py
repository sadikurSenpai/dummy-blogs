from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    """All configuration is read from the .env file at the project root."""

    # DB connection parts kept separate so special characters (like @ in a
    # password) never clash with URL syntax — see database_url below.
    db_user: str
    db_password: str
    db_host: str = "127.0.0.1"
    db_port: int = 3306
    db_name: str

    secret_key: str
    access_token_expire_minutes: int = 60

    model_config = SettingsConfigDict(env_file=".env")

    @property
    def database_url(self) -> URL:
        # URL.create() escapes each part for us, so an @ or ! in the password
        # is handled correctly instead of breaking the connection string.
        return URL.create(
            "mysql+pymysql",
            username=self.db_user,
            password=self.db_password,
            host=self.db_host,
            port=self.db_port,
            database=self.db_name,
        )


# One shared instance the whole app imports.
settings = Settings()
