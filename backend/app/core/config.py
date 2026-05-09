from pydantic import BaseModel

class Settings(BaseModel):
    app_name: str = 'AutoTwin-R API'
    api_key: str = 'dev-autotwinr-key'
    results_dir: str = 'results'

settings = Settings()
