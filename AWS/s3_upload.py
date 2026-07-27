import io
import boto3

from AWS.config import (
    BUCKET_NAME,
    AWS_ACCESS_KEY,
    AWS_SECRET_KEY,
    REGION
)

s3 = boto3.client(
    "s3",
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
    region_name=REGION
)

def upload_resume(file):
    file_name = file.name

    file_bytes = file.read()

    s3.upload_fileobj(
        io.BytesIO(file_bytes),
        BUCKET_NAME,
        file_name
    )
    
    file.seek(0)  

    return file_name