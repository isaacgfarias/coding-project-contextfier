import os
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console

# Using 'rich' for beautiful terminal output (Typer includes/supports this)
console = Console()
app = typer.Typer(help="Consolidate project files for LLM contexts.")


def is_binary(file_path: Path) -> bool:
    """Detection via null-byte check."""
    try:
        with open(file_path, "rb") as f:
            return b"\x00" in f.read(1024)
    except Exception:
        return True


def get_file_content(file_path: Path) -> str:
    """Safe read with fallback error message."""
    try:
        return file_path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, PermissionError) as e:
        return f"--- Error reading {file_path.name}: {e} ---"


@app.command()
def main(
    source_path: Path = typer.Argument(..., help="Source directory to scan"),
    destination_file: Optional[Path] = typer.Argument(
        None, help="Output file (defaults to ~/Downloads/context.txt)"
    ),
):
    """
    Consolidates all text-based files in a directory into a single file.
    Automatically ignores hidden folders and binary files.
    """
    # Handle defaults and path expansion
    src = source_path.expanduser()
    dest = (
        destination_file.expanduser()
        if destination_file
        else Path("~/Downloads/context.txt").expanduser()
    )

    if not src.is_dir():
        console.print(f"[bold red]Error:[/bold red] {src} is not a directory.")
        raise typer.Exit(code=1)

    ignore_dirs = {
        ".git",
        ".venv",
        "__pycache__",
        "node_modules",
        "dist",
        "build",
    }
    count = 0

    with console.status("[bold green]Consolidating files...") as status:
        with open(dest, "w", encoding="utf-8") as outfile:
            for root, dirs, files in os.walk(src):
                # Prune ignore list
                dirs[:] = [
                    d
                    for d in dirs
                    if (not d.startswith(".") or d == ".streamlit")
                    and d not in ignore_dirs
                ]

                for file in files:
                    if file == "uv.lock":
                        continue

                    # Skip hidden files EXCEPT the specific allowed ones
                    if file.startswith(".") and file not in [
                        ".env",
                        ".gitignore",
                        ".dockerignore",
                    ]:
                        continue

                    file_path = Path(root) / file

                    if file_path.is_file() and not is_binary(file_path):
                        content = get_file_content(file_path)
                        outfile.write(
                            f"""The following content belongs to the file '{file_path.absolute()}':```\n{content}\n```\n\n"""
                        )
                        count += 1

    size_mb = dest.stat().st_size / (1024 * 1024)
    console.print(f"\n[bold green]✔ Done![/bold green]")
    console.print(f"Processed [cyan]{count}[/cyan] files.")
    console.print(f"Output: [yellow]{dest}[/yellow] ([white]{size_mb:.2f} MB[/white])")


if __name__ == "__main__":
    os.system("clear" if os.name != "nt" else "cls")
    app()
