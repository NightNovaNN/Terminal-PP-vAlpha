# Terminal++

Terminal++ is a lightweight wrapper shell that **extends your existing terminal**
with extra commands, built-in docs, and developer-friendly utilities.

It does **not replace** your system shell — it enhances it.

Think: *terminal, but smarter* 🧠⚡

---

## ✨ Features

- Adds custom `++` commands without breaking native ones
- Forwards unknown commands to your system shell
- Built-in documentation system (`doc <command>`)
- Easy to extend (just add commands)
- Minimal, hackable codebase

---

## 🚀 Getting Started

### Requirements
- Python 3.8+

### Run Terminal++
```bash
python terminalpp.py
````

You’ll see:

```py
Terminal++ started (type 'help' for cmds, 'exit' to quit)
Terminal++ >
```

---

## 🧠 Built-in Commands

| Command      | Description                      |
| ------------ | -------------------------------- |
| `help`       | Show Terminal++ commands         |
| `doc <cmd>`  | Show documentation for a command |
| `ls++`       | Enhanced directory listing       |
| `jump <dir>` | Search and jump to a directory   |
| `exit`       | Quit Terminal++                  |

Native shell commands (like `ls`, `cd`, `gcc`, etc.) still work normally.

---

## 📘 Documentation System

Terminal++ includes a simple documentation layer.

Example:

```bash
doc jump
```

Output:

```py
searches and jumps to a directory
```

Docs for native commands and `++` commands are handled internally and can be extended.

---

## 🛠️ Adding a New Command

1. Open `commands.py`
2. Define a function:

```python
def hello_cmd(args):
    print("hello world 👋")
```

3. Register it:

```python
COMMANDS["hello"] = hello_cmd
```

Now you can run:

```bash
hello
```

---

## 🧩 Design Philosophy

* **Wrapper, not replacement**
* **Simple > clever**
* **Docs are a feature**
* **Hackable by default**

Terminal++ is meant to grow via plugins, metadata, and developer tooling.

---

## 🧠 Future Ideas

* Plugin system (`~/.terminalpp/plugins`)
* C version
* `dev build / dev run`
* Project auto-detection
* Error explanation commands
* Config file support

---

## 📜 License

MIT — do whatever you want, just don’t pretend you wrote it!


