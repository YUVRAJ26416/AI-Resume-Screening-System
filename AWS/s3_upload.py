import boto3
import io
from AWS.config import BUCKET_NAME

s3 = boto3.client("s3")

def upload_resume(file):

    file_name = file.name

    # Read file bytes
    file_bytes = file.getvalue()

    # Upload bytes to S3
    s3.upload_fileobj(
        io.BytesIO(file_bytes),
        BUCKET_NAME,
        file_name
    )

    return file_name