"""Conway's Game of Life — versión vectorizada e interactiva."""
from __future__ import annotations

import argparse
import sys

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap


TITLE_COLOR = "#0e0c1f"
BACKGROUND = "#b8c7bf"
DEAD_COLOR = "#748380"
ALIVE_COLOR = "#2f323e"
GRID_COLOR = "#0e0c1f"


PATTERNS: dict[str, list[tuple[int, int]]] = {
    "glider": [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)],
    "blinker": [(0, 0), (0, 1), (0, 2)],
    "pulsar": [
        (0, 2), (0, 3), (0, 4), (0, 8), (0, 9), (0, 10),
        (2, 0), (3, 0), (4, 0), (2, 5), (3, 5), (4, 5),
        (2, 7), (3, 7), (4, 7), (2, 12), (3, 12), (4, 12),
        (5, 2), (5, 3), (5, 4), (5, 8), (5, 9), (5, 10),
        (7, 2), (7, 3), (7, 4), (7, 8), (7, 9), (7, 10),
        (8, 0), (9, 0), (10, 0), (8, 5), (9, 5), (10, 5),
        (8, 7), (9, 7), (10, 7), (8, 12), (9, 12), (10, 12),
        (12, 2), (12, 3), (12, 4), (12, 8), (12, 9), (12, 10),
    ],
    "gosper": [
        (5, 1), (5, 2), (6, 1), (6, 2),
        (5, 11), (6, 11), (7, 11),
        (4, 12), (8, 12),
        (3, 13), (9, 13), (3, 14), (9, 14),
        (6, 15),
        (4, 16), (8, 16),
        (5, 17), (6, 17), (7, 17),
        (6, 18),
        (3, 21), (4, 21), (5, 21),
        (3, 22), (4, 22), (5, 22),
        (2, 23), (6, 23),
        (1, 25), (2, 25), (6, 25), (7, 25),
        (3, 35), (4, 35), (3, 36), (4, 36),
    ],
}


def build_grid(
    size: int, pattern: str, density: float, rng: np.random.Generator
) -> np.ndarray:
    if pattern == "random":
        return (rng.random((size, size)) < density).astype(np.uint8)
    if pattern == "empty":
        return np.zeros((size, size), dtype=np.uint8)

    coords = PATTERNS[pattern]
    grid = np.zeros((size, size), dtype=np.uint8)
    max_r = max(r for r, _ in coords)
    max_c = max(c for _, c in coords)
    if max_r >= size or max_c >= size:
        raise ValueError(
            f"El patrón '{pattern}' requiere un tamaño mínimo de "
            f"{max(max_r, max_c) + 1}; recibido --size {size}."
        )
    off_r = (size - max_r - 1) // 2
    off_c = (size - max_c - 1) // 2
    for r, c in coords:
        grid[r + off_r, c + off_c] = 1
    return grid


def step(grid: np.ndarray) -> np.ndarray:
    neighbors = sum(
        np.roll(np.roll(grid, dr, axis=0), dc, axis=1)
        for dr in (-1, 0, 1)
        for dc in (-1, 0, 1)
        if (dr, dc) != (0, 0)
    )
    survives = (grid == 1) & ((neighbors == 2) | (neighbors == 3))
    born = (grid == 0) & (neighbors == 3)
    return (survives | born).astype(np.uint8)


class GameOfLife:
    def __init__(self, initial: np.ndarray, fps: float):
        self.initial = initial.copy()
        self.grid = initial.copy()
        self.generation = 0
        self.paused = False
        self.interval = 1000.0 / max(fps, 0.1)

        self.fig, self.ax = plt.subplots(facecolor=BACKGROUND)
        self.fig.canvas.manager.set_window_title("Conway's Game of Life")
        cmap = ListedColormap([DEAD_COLOR, ALIVE_COLOR])
        self.mat = self.ax.matshow(self.grid, cmap=cmap, vmin=0, vmax=1)

        n = self.grid.shape[0]
        ticks = np.arange(-0.5, n, 1)
        self.ax.set_xticks(ticks)
        self.ax.set_yticks(ticks)
        self.ax.set_xticklabels([])
        self.ax.set_yticklabels([])
        self.ax.tick_params(length=0)
        self.ax.grid(which="major", color=GRID_COLOR, linewidth=0.5)

        self._title_font = {"size": 14, "color": TITLE_COLOR}
        self._refresh_title()

        self.fig.canvas.mpl_connect("key_press_event", self.on_key)
        self.fig.canvas.mpl_connect("button_press_event", self.on_click)

    def _refresh_title(self) -> None:
        alive = int(self.grid.sum())
        status = " [pausa]" if self.paused else ""
        self.ax.set_title(
            f"Conway's Game of Life — Gen {self.generation} | Vivas {alive}{status}",
            **self._title_font,
        )

    def _advance(self) -> None:
        self.grid = step(self.grid)
        self.generation += 1

    def update(self, _frame: int):
        if not self.paused:
            self._advance()
        self.mat.set_data(self.grid)
        self._refresh_title()
        return [self.mat]

    def on_key(self, event) -> None:
        key = (event.key or "").lower()
        if key == " " or key == "space":
            self.paused = not self.paused
        elif key == "r":
            self.grid = self.initial.copy()
            self.generation = 0
        elif key == "c":
            self.grid = np.zeros_like(self.grid)
            self.generation = 0
        elif key == "s" and self.paused:
            self._advance()
        elif key == "q":
            plt.close(self.fig)
            return
        self.mat.set_data(self.grid)
        self._refresh_title()
        self.fig.canvas.draw_idle()

    def on_click(self, event) -> None:
        if event.inaxes is not self.ax or event.xdata is None or event.ydata is None:
            return
        c = int(round(event.xdata))
        r = int(round(event.ydata))
        n = self.grid.shape[0]
        if 0 <= r < n and 0 <= c < n:
            self.grid[r, c] ^= 1
            self.initial[r, c] ^= 1
            self.mat.set_data(self.grid)
            self._refresh_title()
            self.fig.canvas.draw_idle()

    def run(self) -> None:
        self._anim = animation.FuncAnimation(
            self.fig,
            self.update,
            interval=self.interval,
            blit=False,
            cache_frame_data=False,
        )
        plt.show()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Conway's Game of Life vectorizado e interactivo.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--size", type=int, default=50, help="Lado del grid cuadrado.")
    parser.add_argument(
        "--pattern",
        choices=["random", "empty", *PATTERNS.keys()],
        default="random",
        help="Patrón inicial.",
    )
    parser.add_argument(
        "--density",
        type=float,
        default=0.3,
        help="Probabilidad de célula viva en el patrón 'random' (0.0 a 1.0).",
    )
    parser.add_argument("--fps", type=float, default=4.0, help="Frames por segundo.")
    parser.add_argument("--seed", type=int, default=None, help="Semilla del RNG.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.size < 3:
        print("--size debe ser >= 3", file=sys.stderr)
        return 2
    if not 0.0 <= args.density <= 1.0:
        print("--density debe estar entre 0.0 y 1.0", file=sys.stderr)
        return 2

    rng = np.random.default_rng(args.seed)
    grid = build_grid(args.size, args.pattern, args.density, rng)
    GameOfLife(grid, fps=args.fps).run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
