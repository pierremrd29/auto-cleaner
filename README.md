# auto-cleaner

A minimal, universal auto-cleaner helper script with a clear, ultra-structured implementation.

> **Safety first**: by default, `auto-cleaner` only *scans* and *reports* temporary files.
> Deletion is optional and always asks for explicit confirmation.

---

## 🚀 What it does

- Recursively scans a directory.
- Detects common temporary files:
  - `.tmp`, `.log`, `.cache`
  - filenames ending with `~`
- Counts how many files were found.
- Computes the total disk space they use.
- Optionally deletes them **after** a clear confirmation.

This makes it a tiny, transparent helper to clean noisy folders like `Downloads`, project directories, or `/tmp`.

---

## 🧩 Requirements

- Python **3.8+**
- A terminal (macOS, Linux, Windows with PowerShell or WSL)

No external dependencies.

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/pierrermd29/auto-cleaner.git
cd auto-cleaner

