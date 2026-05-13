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

def list_s3_files(
    bucket_name: str = bucket_name,
    folder_path: str = folder_path,
    aws_access_key: str = aws_access_key,
    aws_secret_key: str = aws_secret_key,
    aws_region: str = "us-east-1",
) -> None:
    """
    Lists all files within a specified S3 folder and prints their paths.

    Args:
        bucket_name:    Target S3 bucket name.
        folder_path:    Folder path within the bucket to list files from.
        aws_access_key: AWS access key ID.
        aws_secret_key: AWS secret access key.
        aws_region:     AWS region of the bucket.
    """
    s3_client = boto3.client(
        "s3",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        region_name=aws_region,
        verify=False,
    )

    prefix = f"{folder_path.strip('/')}/"

    paginator = s3_client.get_paginator("list_objects_v2")
    pages = paginator.paginate(Bucket=bucket_name, Prefix=prefix)

    print(f"\ns3://{bucket_name}/{prefix}")
    print("-" * 60)

    file_count = 0
    for page in pages:
        for obj in page.get("Contents", []):
            key = obj["Key"]
            # Split into folder and filename for display
            folder = key.rsplit("/", 1)[0]
            filename = key.rsplit("/", 1)[1]
            if filename:  # skip if key is a folder placeholder (ends with /)
                size_kb = obj["Size"] / 1024
                modified = obj["LastModified"].strftime("%Y-%m-%d %H:%M:%S")
                print(f"  📁 {folder}/")
                print(f"     📄 {filename}  ({size_kb:.1f} KB)  {modified}")
                file_count += 1

    print("-" * 60)
    print(f"Total files: {file_count}")

if __name__ == "__main__":
    list_s3_files()