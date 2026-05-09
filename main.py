from googleapiclient.discovery import build
from google.oauth2 import service_account

SERVICE_ACCOUNT_FILE = 'cred.json'

SCOPES = ['https://www.googleapis.com/auth/drive.metadata.readonly']

try:
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES
    )

    service = build('drive', 'v3', credentials=creds)
    
    results = service.files().list(pageSize=1).execute()
    files = results.get('files', [])

    print("✅ Conectou com sucesso!")

    if files:
        for f in files:
            print(f"Arquivo encontrado: {f['name']} ({f['id']})")
    else:
        print("⚠️ Conectou, mas não encontrou arquivos.")

except Exception as e:
    print("❌ Erro:")
    print(e)