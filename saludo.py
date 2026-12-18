"""Imprime un saludo en la consola con la librería rich."""

from rich.console import Console
from rich.panel import Panel


def main() -> None:
    Console().print(Panel("¡Hola! Este saludo lo imprime [bold cyan]saludo-vox[/]."))


if __name__ == "__main__":
    main()
