import logging
from azure.identity import DefaultAzureCredential

logging.basicConfig(level=logging.INFO)

cred = DefaultAzureCredential()
cred.get_token("https://management.azure.com/.default")