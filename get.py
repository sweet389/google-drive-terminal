import io
from show_files import show_file
import os
try:
    import tempfile
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaIoBaseDownload
except Exception == ModuleNotFoundError:
    print("Run on your terminal: pip install -r requirements.txt")

def get_file_id(service, file):
    print("ID", file, "ID")
    query = (
        f"name='{file[0]}' "
        f"and mimeType!='application/vnd.google-apps.folder'"
    )
    field = "files(id, name, mimeType)"
    _id = service.files().list(
        q=query,
        fields=field,
    ).execute()
    print("ID", _id, "ID")
    file_data = _id["files"][0]
    return (
        file_data["id"],
        file_data["name"],
        file_data["mimeType"]
    )


def get(service, file):
    temp_path = None
    try:
        file_id, file_name, mime_type = get_file_id(
            service,
            file
        )
        if not mime_type.startswith(
            "application/vnd.google-apps"
        ):
            request = service.files().get_media(
                fileId=file_id
            )
        else:
            export_types = {

                "application/vnd.google-apps.document":
                    "application/pdf",

                "application/vnd.google-apps.spreadsheet":
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",

                "application/vnd.google-apps.presentation":
                    "application/pdf"
            }
            export_mime = export_types.get(mime_type)
            if not export_mime:
                print("Tipo Google não suportado.")
                return None
            request = service.files().export_media(
                fileId=file_id,
                mimeType=export_mime
            )
            
        file_buffer = io.BytesIO()
        downloader = MediaIoBaseDownload(
            file_buffer,
            request
        )
        done = False
        while not done:
            status, done = downloader.next_chunk()
            print(
                f"Download {int(status.progress() * 100)}%"
            )

        ext = os.path.splitext(file_name)[1]
        if not ext:
            if mime_type == "application/pdf":
                ext = ".pdf"
            elif mime_type.startswith("image/"):
                ext = "." + mime_type.split("/")[1]
            elif mime_type.startswith("text/"):
                ext = ".txt"
            else:
                ext = ".bin"
        temp = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=ext
        )
        temp_path = temp.name
        with open(temp_path, "wb") as f:
            f.write(file_buffer.getvalue())
        print(f"Arquivo temporário: {temp_path}")
        show_file(temp_path)
        return temp_path

    except HttpError as error:
        print(f"An error occurred: {error}")
        return None