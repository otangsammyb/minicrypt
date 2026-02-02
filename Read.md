# MiniCrypt 🔐 v1.1.0

A production-ready Python library and desktop application for deriving secure 256-bit private keys from large-integer seeds.

---

## 🛠 Project Components
This project is organized into a **Flat Layout** for simplicity and immediate execution:

* `core.py`: The engine. Handles SHA-256 hashing, modular math, and logging.
* `gui.py`: The face. A Tkinter-based desktop app for generating keys.
* `check_system.py`: The doctor. A quick diagnostic tool to verify the setup.
* `minicrypt.log`: The memory. Automatically records activity (created on first run).

---

## 🚀 How to Use

### 1. Requirements
Ensure you have Python 3.8+ installed. You will also need `pytest` if you plan to run automated tests:
```bash
pip install pytest

2. Running the GUI

To open the desktop application:
Bash

python gui.py

3. Using as a Library

You can import MiniCrypt into your own scripts:
Python

from core import MiniCrypt

# Initialize with a list containing your large number
vault = MiniCrypt(seed_data=[23458685094889984744])

# Derive the key
key = vault.derive_private_key()
print(f"Your Secure Key: {key}")

🛡 Security & Logging

MiniCrypt follows best practices by separating logic from interface.

    Logging: All initializations and derivations are logged to minicrypt.log.

    Privacy: The logger is configured to record events (timestamps), but never the seed or the resulting key.

🧪 Development & Testing

To ensure the mathematical logic remains consistent after any changes, run:
Bash

pytest

📜 License

MIT License - Feel free to use and modify for your own projects.


---

### 2. How to "Render" the README
Since this is a `.md` (Markdown) file, it looks like plain text in Notepad, but it turns into a beautiful webpage when uploaded to GitHub.



### 3. Final Verification
Before you close the lid on this project:
1.  **Does the README match your version?** Yes, we set it to `1.1.0`.
2.  **Are the instructions accurate?** Yes, it uses the `python gui.py` command we tested.

---

### What's your final move?
You have the code, the tests, the logs, the GUI, the executable, and now the documentation. You've officially built a **Full-Stack Desktop Cryptography Tool**.

**Would you like me to help you write a `.gitignore` file?** (This is a tiny file tha