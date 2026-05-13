from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

def get_secret(
    secret_name: str,
    vault_url: str = "https://<my_keyvault>.vault.azure.net/",
) -> str:
    """
    Retrieves a single secret from Azure Key Vault.
    Authentication is handled via DefaultAzureCredential (uses your
    active 'az login' session when running locally in VS Code).

    Args:
        secret_name: Name of the secret to retrieve.
        vault_url:   Full URL of the Azure Key Vault.

    Returns:
        The secret value as a string.
    """
    credential = DefaultAzureCredential()
    client = SecretClient(vault_url=vault_url, credential=credential)

    secret = client.get_secret(secret_name)
    print(f"✅ Retrieved secret: '{secret_name}'")

    return secret.value


if __name__ == "__main__":
    # Retrieve secrets one at a time and assign to variables
    bucket_name    = get_secret("AWSS3-BucketName")
    folder_path    = get_secret("AWSS3-PBIFolderPath")
    aws_access_key = get_secret("AWSS3-AccessKey")
    aws_secret_key = get_secret("AWSS3-SecretKey")

    # Secrets are now ready to use
    print("\nAll secrets loaded.")
    print("aws_access_key  =", aws_access_key)