import os
import mimetypes
from io import BytesIO
from PIL import Image
from rich.console import Console
from rich.syntax import Syntax
from rich.panel import Panel
from rich.text import Text

console = Console()


def show_file(filepath):
    mime, _ = mimetypes.guess_type(filepath)

    if mime is None:
        console.print("[red]Tipo de arquivo desconhecido.[/red]")
        return

    # ---------------- TEXTO ----------------
    if mime.startswith("text"):
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        syntax = Syntax(content, "python", theme="monokai", line_numbers=True)
        console.print(syntax)

    # ---------------- IMAGEM ----------------
    elif mime.startswith("image"):
        img = Image.open(filepath)

        console.print(
            Panel.fit(
                f"[green]Imagem:[/green] {filepath}\n"
                f"Tamanho: {img.size[0]}x{img.size[1]}\n"
                f"Modo: {img.mode}"
            )
        )
        largura_terminal = 160

        aspect_ratio = img.height / img.width

        altura = int(largura_terminal * aspect_ratio * 0.55)

        img = img.resize((largura_terminal, altura))

        # ASCII preview simples
        img = img.convert("L")
        img.thumbnail((80, 40))
        chars = """█ ▓ ▒ ░ ▀ ▄ █ | - , ."""
        pixels = img.getdata()
        ascii_img = ""

        for i, pixel in enumerate(pixels):
            ascii_img += chars[pixel // 26]
            if (i + 1) % img.width == 0:
                ascii_img += "\n"

        console.print(ascii_img,width=300, height=36)

    # ---------------- PDF ----------------
    elif mime == "application/pdf":
        console.print(
            Panel.fit(
                f"[red]PDF detectado[/red]\nArquivo: {filepath}"
            )
        )

    # ---------------- OUTROS ----------------
    else:
        console.print(
            Panel.fit(
                f"[yellow]Arquivo:[/yellow] {filepath}\n"
                f"MIME: {mime}"
            )
        )