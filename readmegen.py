#!/usr/bin/env python3
import os
import sys

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print("==============================================")
    print("⚡ Welcome to readme-gen — Interactive Markdown Scaffolder ⚡")
    print("==============================================\n")

def get_input(prompt, default=""):
    suffix = f" [{default}]: " if default else ": "
    user_input = input(prompt + suffix).strip()
    return user_input if user_input else default

def main():
    clear_screen()
    print_header()

    # 1. Gather Project Metadata
    print("📝 Project Essentials:")
    title = get_input("👉 Project Name", os.path.basename(os.getcwd()))
    description = get_input("👉 Short Description/Purpose")
    author = get_input("👉 Author Name")
    
    print("\n📦 Installation & Usage:")
    lang = get_input("👉 Main language/framework (e.g., Python, Node.js, C++)", "Python")
    
    if lang.lower() == "python":
        def_install = "pip install -r requirements.txt"
        def_run = f"python {title.lower()}.py"
    elif lang.lower() in ["node", "nodejs", "javascript"]:
        def_install = "npm install"
        def_run = "npm start"
    else:
        def_install = "make build"
        def_run = "./main"

    install_cmd = get_input("👉 Installation Command", def_install)
    run_cmd = get_input("👉 Execution/Run Command", def_run)

    print("\n✨ Features & Configuration:")
    features_input = get_input("👉 Enter key features (separated by commas)")
    features = [f.strip() for f in features_input.split(",")] if features_input else []

    print("\n📝 Open Source Licensing:")
    print("1) MIT")
    print("2) GPL v3")
    print("3) Unlicense")
    license_choice = get_input("👉 Choose a license (1-3)", "1")

    license_name = "MIT"
    if license_choice == "2":
        license_name = "GPL v3"
    elif license_choice == "3":
        license_name = "Unlicense"

    # 2. Build the Markdown Safe and Clean
    lines = [
        f"# 🚀 {title}\n",
        f"{description}\n",
        f"Built with **{lang}** by [{author}](https://github.com/).\n",
        "---\n",
        "## ✨ Features\n"
    ]

    if features:
        for f in features:
            lines.append(f"- **{f}**\n")
    else:
        lines.append("- **Feature 1:** Clean and modular architecture.\n")
        lines.append("- **Feature 2:** Efficient execution layout.\n")

    lines.extend([
        "\n---\n",
        "## 🛠️ Installation & Setup\n",
        f"Make sure you have `{lang}` installed on your system environment, then execute the following commands in your terminal:\n",
        "```bash",
        "# Clone the repository",
        f"git clone [https://github.com/username/](https://github.com/username/){title.lower()}.git",
        f"cd {title.lower()}",
        "",
        "# Install dependencies",
        f"{install_cmd}",
        "```\n",
        "## 🚀 Running the Utility\n",
        "To launch the application, execute:\n",
        "```bash",
        f"{run_cmd}",
        "```\n",
        "---\n",
        "## 🔒 Safe Operation & Testing\n",
        "This project is built defensively to prevent data mutation without user validation. Always check configurations before launching deployment pipelines.\n",
        "---\n",
        "## 📝 License\n",
        f"This project is licensed under the **{license_name} License**. Feel free to use, modify, and distribute the application according to its open-source parameters.\n"
    ])

    # 3. Write out to README.md file
    filename = "README.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print("\n--------------------------------------------------")
    print(f"🎉 Success! Beautiful {filename} generated in this folder.")
    print("--------------------------------------------------")

if __name__ == "__main__":
    main()
