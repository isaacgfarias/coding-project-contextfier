# Contextfy 🚀

**Contextfy** is a lightweight CLI utility designed to consolidate entire software projects into a single, well-formatted text file. It is specifically built to help developers provide full codebase context to Large Language Models (LLMs) like ChatGPT, Claude, or Gemini.

## ✨ Features

* **Smart Consolidation**: Aggregates all text-based files into one `.txt` file.

* **LLM-Friendly Formatting**: Wraps each file's content in clear headers and Markdown code blocks, making it easy for AI to parse file paths and contents.

* **Automatic Filtering**:

  * Ignores binary files (images, executables, etc.) using null-byte detection.

  * Skips common dependency folders (`node_modules`, `.venv`, `__pycache__`, `uv.lock`).

  * Automatically excludes hidden metadata folders (like `.git`).

* **Selective Inclusion**: Explicitly keeps important configuration files like `.env`, `.gitignore`, `.streamlit` and `.dockerignore`.

* **Beautiful Terminal UI**: Uses `rich` for status updates, progress tracking, and styled output summaries.

## 🛠 Installation

This project uses [uv](https://github.com/astral-sh/uv) for fast Python package management.

1. **Clone the repository**:

    ```bash
    git clone https://github.com/yourlog/contextfy.git
    cd contextfy
    ```

2. **Sync dependencies**:

   ```bash
   uv sync
   ```

## 🚀 Usage

You can run the script directly using `uv run`:

```bash
uv run main.py [SOURCE_DIR] [DESTINATION_FILE]
```

### Examples

**Consolidate the current directory** (defaults output to `~/Downloads/context.txt`):

```bash
uv run main.py .
```

**Consolidate a specific project to a custom location**:

```bash
uv run main.py ~/Documents/my-web-app ./full_context.txt
```

### Arguments

| Argument | Description | Default | 
 | ----- | ----- | ----- | 
| `source_path` | The directory you want to scan and consolidate. | *Required* | 
| `destination_file` | Path where the consolidated text file will be saved. | `~/Downloads/context.txt` | 

## 📁 Technical Details

* **Language**: Python 3.11+

* **Core Libraries**:

  * `Typer`: For the command-line interface.

  * `Rich`: For terminal styling and status spinners.

  * `Pathlib`: For robust cross-platform path handling.

## 🛡 License

[MIT](LICENSE) — *Add your license details here.*
