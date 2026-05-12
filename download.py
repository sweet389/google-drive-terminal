try:
    from googleapiclient.http import MediaIoBaseDownload
except Exception == ModuleNotFoundError:
    print("Run on your terminal: pip install -r requirements.txt")
from list import get_folder_in_folder, get_folder_id

def download_file(service,file):
    lolf=None
    file=file[0]
    if "/" in file:
        first_folder=[None]

        first_folder[0]=file.split("/")[0]
        if len(file.split("/")) > 2:
            target_folder=file.split("/")[-2]
            print(first_folder, target_folder)
            lolf=get_folder_in_folder(service,get_folder_id(service, first_folder), target_folder)
        else:
            lolf=get_folder_id(service,first_folder)
    print("DF",lolf)    
    #service.files.download.get_media(file_id)