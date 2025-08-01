from azure.storage.blob import generate_blob_sas, BlobSasPermissions
from datetime import datetime, timedelta


def get_image_sas_url(account_name, container_name, blob_name, account_key):
    sas_token = generate_blob_sas(
        account_name=account_name,
        container_name=container_name,
        blob_name=blob_name,
        account_key=account_key,
        permission=BlobSasPermissions(read=True),
        expiry=datetime.utcnow() + timedelta(hours=2)  # Expira en 2 horas
    )
    return f"https://{account_name}.blob.core.windows.net/{container_name}/{blob_name}?{sas_token}"
