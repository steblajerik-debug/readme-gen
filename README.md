# 🚀 readme-gen-cli

An interactive, terminal-based markdown scaffolder built to save developers from the boring chore of writing documentation. Instead of copying and pasting formatting blocks manually, `readme-gen` runs a quick terminal questionnaire and spits out a beautiful, production-ready `README.md` in seconds.

---

## ✨ Features

- **⚡ Zero Overhead:** Lightning-fast script built with standard Python libraries.
- **📦 Smart Boilerplate:** Automatically detects target framework defaults (Python, Node.js, etc.) to pre-fill installation and execution blocks.
- **📝 License Integration:** Instantly sets up standardized licensing blocks for popular open-source variants (MIT, GPL v3, Public Domain).
- **🛠️ Global Command Sync:** Binds cleanly into your shell path for unified execution across any project directory.

---

## 📥 Installation & Environment Setup

Choose the setup instructions matching your operating system to link the `readme-gen` command globally.

### 🐧 Linux (Arch / Debian / Fedora)

Linux distributions enforce **PEP 668**, meaning standard `pip install` commands will block you from accidentally mutating system packages. Follow these steps to bypass or use isolated environments safely:

1. **Clone the repository workspace:**
   ```bash
   git clone [https://github.com/steblajerik-debug/readme-gen.git](https://github.com/steblajerik-debug/readme-gen.git)
   cd readme-gen

```

2. **Link the package locally:**
Use the `--break-system-packages` flag. Because we use editable mode (`-e`), it only adds a lightweight symlink pointing back to your project directory instead of cluttering system folders:
```bash
pip install -e . --break-system-packages

```


3. **Configure Environment Paths:**
If your shell says `command not found`, your local user binaries directory isn't in your system path.
* **For Fish Shell users:**
```fish
fish_add_path ~/.local/bin

```


* **For Bash/Zsh users:**
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc

```





---

### 🪟 Windows (Command Prompt / PowerShell)

1. **Clone the repository workspace:**
```powershell
git clone [https://github.com/steblajerik-debug/readme-gen.git](https://github.com/steblajerik-debug/readme-gen.git)
cd readme-gen

```


2. **Install the package locally:**
```powershell
pip install -e .

```


3. **Configure Environment Paths (If needed):**
If Windows fails to recognize the global `readme-gen` command, you need to append Python's script directory to your environment variables:
* Press `Win + R`, type `sysdm.cpl`, and hit Enter.
* Go to **Advanced** -> **Environment Variables**.
* Under **User variables**, select `Path` and click **Edit**.
* Click **New** and paste your Python Scripts path (typically `%%USERPROFILE%%\AppData\Local\Programs\Python\Python3X\Scripts`).
* Click **OK** and restart your terminal window.



---

## 🛠️ Compiling into a Standalone Executable

If you want to compile `readme-gen` into a single binary that runs on computers without Python installed, you can freeze it using PyInstaller.

First, install PyInstaller on your build system:

```bash
# On Linux:
pip install pyinstaller --break-system-packages

# On Windows:
pip install pyinstaller

```

### 🐧 Compiling on Linux

Run the compilation command from your project root folder:

```bash
pyinstaller --onefile --clean readmegen.py

```

* **Output location:** Check the newly generated `./dist/` directory for your compiled binary.
* **Make it executable:** ```bash
chmod +x dist/readmegen
./dist/readmegen
```


```



### 🪟 Compiling on Windows

Run this command inside PowerShell or CMD within the project root folder:

```powershell
pyinstaller --onefile --clean --console readmegen.py

```

* **Output location:** Check the newly generated `.\dist\` folder. You will find a standalone `readmegen.exe` asset ready to be distributed or added directly to your Windows release pages.

---

## 🚀 Running the Utility

Once installed globally or compiled, switch to **any software repository directory** on your machine and simply run:

```bash
readme-gen

```

Follow the interactive prompts to feed the generator your project's technical specifications. The tool will instantly draft a fully structured, visually organized `README.md` directly into that directory.

---

## 📝 License

This project is open-source and available under the parameters of the **MIT License**. Feel free to fork, expand, or customize the generation templates to fit your workflow.

```

```
