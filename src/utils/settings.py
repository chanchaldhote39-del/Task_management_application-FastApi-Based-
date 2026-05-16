from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",extra="ignore") #Tells Pydantic 👉 “Read variables from .env file”.

    DB_CONNECTION:str #👉 DB_CONNECTION must be string type. Pydantic validates it automatically.

Settings = Settings() #Creates object instance.


# BaseSettings automatically reads values from:
# .env
# system environment variables and converts them into Python variables.