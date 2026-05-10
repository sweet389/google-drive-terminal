from googleapiclient.discovery import build
from google.oauth2 import service_account
SERVICE_ACCOUNT_FILE = "cred.json"
SCOPES = ['https://www.googleapis.com/auth/drive']

try:
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES
    )
    service = build('drive', 'v3', credentials=creds)
    print(f"[Connected] {service}")
except Exception as e:
    print(f"[ERROR] {e}")