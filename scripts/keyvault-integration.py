from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from azureml.core import Workspace
from azureml.core.keyvault import Keyvault

# Initialize Key Vault client
# Note: Ensure you have proper authentication setup (e.g. az login or managed identity)
credential = DefaultAzureCredential()
keyvault_uri = "https://ai-infra-kv.vault.azure.net/"
secret_client = SecretClient(vault_url=keyvault_uri, credential=credential)

# Example usage: Store secrets
# secret_client.set_secret("ml-model-api-key", "supersecretapikey123")
# secret_client.set_secret("database-connection-string", "Server=tcp:...")

# Integrate with Azure ML
try:
    ws = Workspace.from_config()
    keyvault = Keyvault(ws)
    # keyvault.set_secret(name="storage-account-key", value="storagekey123")
    print("Key Vault integration initialized.")
except Exception as e:
    print(f"Error initializing AML Key Vault: {e}")
