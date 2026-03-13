# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "click",
#     "matplotlib",
# ]
# ///
# This work is marked CC0 1.0.


import sys
from pathlib import Path
from textwrap import fill

import click
import matplotlib.pyplot as plt


def _build_grid(tasks: list[str]) -> list[list[str]]:
    if len(tasks) != 25:
        raise SystemExit(
            f"Expected exactly 25 tasks from STDIN (one per line), got {len(tasks)}.",
        )
    grid: list[list[str]] = []
    for r in range(5):
        row: list[str] = []
        for c in range(5):
            row.append(tasks[r * 5 + c])
        grid.append(row)
    return grid


def _draw_grid(ax, color: str = "black", lw: float = 1.2) -> None:
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 5)
    ax.set_facecolor("white")
    ax.axis("off")
    for i in range(6):
        ax.plot([0, 5], [i, i], color=color, linewidth=lw)
        ax.plot([i, i], [0, 5], color=color, linewidth=lw)


def _place_text(ax, grid: list[list[str]], wrap_width: int = 14) -> None:
    for r in range(5):
        for c in range(5):
            txt = grid[r][c]
            wrapped = fill(txt, width=wrap_width)
            x = c + 0.5
            y = 4.5 - r  # top-to-bottom placement
            ax.text(
                x,
                y,
                wrapped,
                ha="center",
                va="center",
                fontsize=10.5,
                color="black",
            )


def make_bingo_file(
    tasks: list[str],
    output_path: Path,
    title: str,
    subtitle: str,
    instructions: str,
) -> Path:
    # A4 portrait, black & white
    fig = plt.figure(figsize=(8.27, 11.69), dpi=300, facecolor="white")
    plt.rcParams["text.color"] = "black"
    plt.rcParams["axes.edgecolor"] = "black"

    fig.text(
        0.5,
        0.965,
        title,
        ha="center",
        va="top",
        fontsize=20,
        fontweight="bold",
        color="black",
    )
    fig.text(0.5, 0.94, subtitle, ha="center", va="top", fontsize=12, color="black")
    fig.text(
        0.5,
        0.125,
        instructions,
        ha="center",
        va="bottom",
        fontsize=10,
        color="black",
    )

    left, bottom, width, height = 0.08, 0.17, 0.84, 0.74
    ax = fig.add_axes([left, bottom, width, height])

    _draw_grid(ax, color="black", lw=1.2)
    grid = _build_grid(tasks)
    _place_text(ax, grid)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
    return output_path


@click.command()
@click.option("--title", required=True, help="Card title text.")
@click.option("--subtitle", required=True, help="Subtitle text.")
@click.option("--instructions", required=True, help="Instruction line at the bottom.")
@click.option(
    "-o",
    "--output",
    "output_path",
    type=click.Path(dir_okay=False, writable=True, path_type=Path),
    required=True,
    help="Output file path.",
)
def main(
    title: str,
    subtitle: str,
    instructions: str,
    output_path: Path,
) -> None:
    raw = sys.stdin.read()
    tasks = [line.strip() for line in raw.splitlines() if line.strip()]
    make_bingo_file(
        tasks=tasks,
        output_path=output_path,
        title=title,
        subtitle=subtitle,
        instructions=instructions,
    )


if __name__ == "__main__":
    main()
