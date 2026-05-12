def get_folder_id(service, folder):
    print("ID",folder,"ID")
    query=f"name='{folder[0]}' and mimeType='application/vnd.google-apps.folder'"
    field="files(id, name, mimeType)"
    _id=service.files().list(
        q=query,
        fields=field,
        ).execute()
    print("ID", _id, "ID")
    id=_id["files"][0]["id"]
    name=_id["files"][0]["name"]
    return id,name

def get_folder_in_folder(service,id_atual,folder_alvo):
    query=f"name='{folder_alvo}' and mimeType='application/vnd.google-apps.folder' and '{id_atual}' in parents"
    field="files(id, name)"
    print("GFF",query,"GFF")
    try:
        rs=service.files().list(
            q=query,
            fields=field,
            ).execute()
        return rs["files"][0]["id"]
    except Exception as e:
        print("[ERROR] ",e)
        print("Probally your folder is not a folder, it is a file\n Or This is a HTTP ERROR")

def listr(service):
    rs=service.files().list(
        q="sharedWithMe=true",
        ).execute()
    for arq in rs["files"]:
        if arq['mimeType'] == "application/vnd.google-apps.folder":
            print(f".{arq['name']}/")
        else:
            print(f".{arq['name']}")
    return None


def listff(service,folder:list,id:str=None):
    folder_for_print=folder[0]
    if "/" in folder[0]:
        folder=folder[0].split("/")
    final_folder=folder[-1]
    print("LF",folder, len(folder),"LF")
    print("LF",final_folder,"LF")
    if not id:
        id,name_id=get_folder_id(service,folder)
    if id:
        if final_folder != folder[0]:
            actual_id=id
            for tentativa in range(0,len(folder)-1):
                print("FOR",folder[tentativa+1],tentativa, "FOR")
                actual_id=get_folder_in_folder(service,actual_id,folder[tentativa+1])
                print("FOR",actual_id,"FOR")
            id=actual_id       
        query=f"'{id}' in parents"
        field="files(id, name, mimeType)"
        rs=service.files().list(
        q=query,
        fields=field,
        ).execute()
        for arq in rs['files']:
            if arq['mimeType'] == "application/vnd.google-apps.folder":
                print(f"{folder_for_print}/{arq['name']}/")
            else:
                print(f"{folder_for_print}/{arq['name']}")
        