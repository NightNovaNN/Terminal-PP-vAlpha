# terminalpp.py
import subprocess
import shlex
from commands import COMMANDS

PROMPT = "Terminal++ > "

def run_native(cmd):
    try:
        subprocess.run(cmd, shell=True)
    except Exception as e:
        print(f"[error] {e}")

def main():
    print(" Terminal++ started (type 'help' for cmds, 'exit' to quit)")
    while True:
        try:
            raw = input(PROMPT).strip()
            if not raw:
                continue

            if raw == "exit":
                print(" peace")
                break

            parts = shlex.split(raw)
            cmd = parts[0]
            args = parts[1:]

            if cmd in COMMANDS:
                COMMANDS[cmd](args)
            else:
                run_native(raw)

        except KeyboardInterrupt:
            print("\n(use 'exit' to quit)")
        except Exception as e:
            print(f"[fatal] {e}")

if __name__ == "__main__":
    main()
