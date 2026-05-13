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


def delete_file_from_s3(
    file_name: str,
    bucket_name: str = bucket_name,
    folder_path: str = folder_path,
    aws_access_key: str = aws_access_key,
    aws_secret_key: str = aws_secret_key,
    aws_region: str = "us-east-1",
) -> None:
    """
    Delete a specific file from an S3 bucket.

    Args:
        file_name:      Name of the file to delete in S3.
        bucket_name:    Target S3 bucket name.
        folder_path:    Folder path within the bucket (no leading/trailing slashes needed).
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

    # Build the full S3 key, e.g. "data/uploads/output.csv"
    s3_key = f"{folder_path.strip('/')}/{file_name}"

    s3_client.delete_object(
        Bucket=bucket_name,
        Key=s3_key,
    )

    print(f"Deleted s3://{bucket_name}/{s3_key}")


def delete_all_files_from_s3(
    bucket_name: str = bucket_name,
    folder_path: str = folder_path,
    aws_access_key: str = aws_access_key,
    aws_secret_key: str = aws_secret_key,
    aws_region: str = "us-east-1",
    vault_url: str = "https://<my_keyvault>.vault.azure.net/",
) -> None:
    """
    Delete all files from an S3 folder. Requires user confirmation.

    Args:
        bucket_name:    Target S3 bucket name.
        folder_path:    Folder path within the bucket (no leading/trailing slashes needed).
        aws_access_key: AWS access key ID.
        aws_secret_key: AWS secret access key.
        aws_region:     AWS region of the bucket.
        vault_url:      Azure Key Vault URL (for display in warning).
    """
    s3_client = boto3.client(
        "s3",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        verify=False,
        region_name=aws_region,
    )

    # Build the folder prefix
    folder_prefix = f"{folder_path.strip('/')}/"

    # List all objects in the folder
    response = s3_client.list_objects_v2(Bucket=bucket_name, Prefix=folder_prefix)
    
    if "Contents" not in response or len(response["Contents"]) == 0:
        print(f"No files found in s3://{bucket_name}/{folder_prefix}")
        return

    file_count = len(response["Contents"])

    # Warning message with confirmation
    print("=" * 60)
    print("WARNING: You are about to delete ALL files in S3!")
    print("=" * 60)
    print(f"Vault URL:    {vault_url}")
    print(f"Bucket:       {bucket_name}")
    print(f"Folder:       {folder_path}")
    print(f"Files to delete: {file_count}")
    print("=" * 60)
    
    confirmation = input("Type 'Y' to confirm deletion: ")
    
    if confirmation.strip().upper() != "Y":
        print("Deletion cancelled.")
        return

    # Delete all objects
    for obj in response["Contents"]:
        s3_client.delete_object(Bucket=bucket_name, Key=obj["Key"])
        print(f"Deleted: {obj['Key']}")

    print(f"\nDeleted {file_count} file(s) from s3://{bucket_name}/{folder_prefix}")


# --- Example usage ---
if __name__ == "__main__":
    #delete_all_files_from_s3()
    delete_file_from_s3("test.csv")
    # delete_all_files_from_s3()
