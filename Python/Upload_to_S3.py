import boto3
import pandas as pd
from io import StringIO
import boto3
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

def get_secret(
    secret_name: str,
    vault_url: str = "https://<my_keyvault>.vault.azure.net/",
) -> str:

    credential = DefaultAzureCredential()
    client = SecretClient(vault_url=vault_url, credential=credential)
    secret = client.get_secret(secret_name)
    return secret.value

bucket_name    = get_secret("AWSS3-BucketName")
folder_path    = get_secret("AWSS3-PBIFolderPath")
aws_access_key = get_secret("AWSS3-AccessKey")
aws_secret_key = get_secret("AWSS3-SecretKey")

def upload_df_to_s3(
    df: pd.DataFrame,
    bucket_name: str = bucket_name,
    folder_path: str = folder_path,
    file_name: str = "test.csv",
    aws_access_key: str = aws_access_key,
    aws_secret_key: str = aws_secret_key,
    aws_region: str = "us-east-1",
) -> None:
    """
    Upload a Pandas DataFrame as a CSV file to an S3 bucket.

    Args:
        df:             DataFrame to upload.
        bucket_name:    Target S3 bucket name.
        folder_path:    Folder path within the bucket (no leading/trailing slashes needed).
        file_name:      Name of the CSV file to create in S3.
        aws_access_key: AWS access key ID.
        aws_secret_key: AWS secret access key.
        aws_region:     AWS region of the bucket.
    """
    s3_client = boto3.client(
        "s3",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        verify=False,
        region_name=aws_region,
    )

    # Serialise DataFrame to CSV in memory (no temp file needed)
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)

    # Build the full S3 key, e.g. "data/uploads/output.csv"
    s3_key = f"{folder_path.strip('/')}/{file_name}"

    s3_client.put_object(
        Bucket=bucket_name,
        Key=s3_key,
        Body=csv_buffer.getvalue(),
    )

    print(f"Uploaded to s3://{bucket_name}/{s3_key}")


# --- Example usage ---
if __name__ == "__main__":
    sample_df = pd.DataFrame({
        "id":   [1, 2, 3],
        "name": ["Alice", "Bob", "Charlie"],
        "score": [95.5, 87.0, 92.3],
    })

    upload_df_to_s3(sample_df)