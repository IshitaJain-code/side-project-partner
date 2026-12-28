from pathlib import Path

from pydantic_settings import BaseSettings , SettingsConfigDict 

# Locate the project root directory
BASE_DIR = Path(__file__).resolve().parents[3]

class Settings(BaseSettings):
    """ Application configuration. Values are loaded from the .env file"""
    APP_NAME : str 
    APP_ENV : str
    DEBUG : bool
    DATABASE_URL : str 
    
    model_config = SettingsConfigDict(
        env_file = BASE_DIR / ".env" ,
        env_file_encoding = "utf-8" ,
        case_sensitive = False ,
        extra = "ignore"
    )
    
#Create a setting instance to be used throughout the application
settings = Settings()    
