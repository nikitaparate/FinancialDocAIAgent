from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # AWS
    aws_region: str = "ap-south-1"
    aws_access_key_id: str
    aws_secret_access_key: str
    
    # Bedrock
    bedrock_model_id: str = "anthropic.claude-3-5-sonnet-20241022-v2:0"
    bedrock_embedding_model_id: str = "amazon.titan-embed-text-v2:0"
    
    # Database
    database_url: str
    
    # S3
    s3_bucket_name: str
    
    # DynamoDB
    dynamodb_table_name: str = "edgaragent-conversations"
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings() -> Settings:
    return Settings()