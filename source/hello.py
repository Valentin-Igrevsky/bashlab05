import typer
from rich import print as rprint

def main(
    name: str,
    lastname: str = typer.Option("", help="Фамилия пользователя."),
    formal: bool = typer.Option(False, "--formal", "-f", help="Использовать формальное приветствие."),
):
    """
    Говорит "Привет" пользователю, опционально используя фамилию и формальный стиль.
    """
    if formal:
        rprint(f"[bold green]Добрый день, {name} {lastname}![/bold green]")
    else:
        rprint(f"[bold cyan]Привет, {name}![/bold cyan]")

if __name__ == "__main__":
    typer.run(main)
