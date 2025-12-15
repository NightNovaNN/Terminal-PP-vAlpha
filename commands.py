# commands.py
import os
import shutil

def help_cmd(args):
    print("""
 Terminal++ Commands

help            show this menu
doc <cmd>       explain a command
ls++            better ls
jump <dir>      jump to dir if exists
""")

def doc_cmd(args):
    if not args:
        print("usage: doc <command>")
        return
    
    docs = {
        "ls": "lists directory contents",
        "cd": "changes directory",
        "gcc": "GNU C compiler",
        "python": "runs python scripts",

        # Terminal++ commands
        "help": "shows Terminal++ help menu",
        "doc": "shows documentation for a command",
        "ls++": "enhanced ls with icons",
        "jump": "searches and jumps to a directory"
    }


    cmd = args[0]
    print(docs.get(cmd, "no docs found "))

def lspp_cmd(args):
    path = args[0] if args else "."
    try:
        for item in os.listdir(path):
            full = os.path.join(path, item)
            if os.path.isdir(full):
                print(f" {item}")
            else:
                print(f" {item}")
    except Exception as e:
        print(f"ls++ error: {e}")

def jump_cmd(args):
    if not args:
        print("usage: jump <dir>")
        return

    target = args[0]
    for root, dirs, _ in os.walk("."):
        if target in dirs:
            os.chdir(os.path.join(root, target))
            print(f"⚡ jumped to {os.getcwd()}")
            return
    print("dir not found")

COMMANDS = {
    "help": help_cmd,
    "doc": doc_cmd,
    "ls++": lspp_cmd,
    "jump": jump_cmd,
}
