from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text
from rich.align import Align
from rich.progress import BarColumn, Progress, TextColumn
from rich.table import Table

def create_debate_layout():
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="main_area"),
        Layout(name="footer", size=3)
    )
    layout["main_area"].split_row(
        Layout(name="panel_a"),
        Layout(name="panel_b")
    )
    return layout

def generate_header(topic) -> Panel:
    return Panel(
        Align.center(f"[bold yellow]THE GREAT DEBATE:[/] [bold cyan]{topic}[/]"),
        border_style="bright_blue"
    )

def generate_debater_panel(persona, statement, is_active) -> Panel:
    border_col = persona.color.split()[-1] if is_active else "dim white"
    if is_active:
        content = Text.from_markup(f"\n{statement}")
    else:
        content = Text.from_markup(f"\n[dim]{statement}[/]")
    
    return Panel(
        content,
        title=f"[{persona.color}]{persona.title} ({persona.name})[/]",
        border_style=border_col,
        padding=(1, 2)
    )

def generate_footer(round_num, tension) -> Panel:
    # Use a progress bar for tension
    tension_col = "green" if tension < 40 else "yellow" if tension < 75 else "red"
    bar_width = int(tension / 5)
    tension_bar = f"[{tension_col}]" + "█" * bar_width + "░" * (20 - bar_width) + f"[/] {tension}%"
    
    table = Table.grid(expand=True)
    table.add_column(justify="left", ratio=1)
    table.add_column(justify="right", ratio=1)
    table.add_row(
        f" [bold]ROUND:[/] {round_num}",
        f"[bold]IDEOLOGICAL TENSION:[/] {tension_bar} "
    )
    
    return Panel(table, border_style="dim white")
