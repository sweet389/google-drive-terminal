import argparse
from list import listff, listr
from get import get
from download import download_file
#from save import save
#from update import update
#from delete import delete
import creds

parser = argparse.ArgumentParser(description="Google Drive Terminal Tool")
exclusive = parser.add_mutually_exclusive_group(required=True)

exclusive.add_argument("-sv", "--save",nargs="?",const="./", help="Save File On Your Drive (-sv <file>)")
exclusive.add_argument("-dw", "--download",nargs=1, help="Download a File On Your Drive (-dw <file>)")
exclusive.add_argument("-dl", "--delete",nargs=1, help="Delete File On Your Drive (-dl <file>)")
exclusive.add_argument("-lr", "--list-root",action="store_true",default=None, help="List Files On Your Root Or The Ones You Share Drive")
exclusive.add_argument("-lf", "--list-folder",nargs=1, help="List Files With Folder Filter (-lf <location>) <- Do Not Write A / In The End Of The Location!")
exclusive.add_argument("--get",nargs=1, help="Get a File On Your Drive (--get <location>)")

args = parser.parse_args()
vars_args = vars(args)
non_arg=["list_root"]
functions = {
    #"save": save,
    #"upload": update,
    #"delete": delete,
    "list_root": listr,
    "list_folder": listff,
    "get": get,
    "download": download_file
}

for command, arg in vars_args.items():
    #print(command)
    if arg is not None:
        print("A",command,arg, "A")
        if command in functions:
            func = functions[command]
            if command in non_arg or arg == []:
                result = func(creds.service)
            else:
                result = func(creds.service, arg)
            print(f"{command}: {result}")