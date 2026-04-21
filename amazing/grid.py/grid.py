#!/usr/bin/env python3
from __future__ import annotations
from cell import Cell
import random
from time import sleep
import os
# from distances import Distances

RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
RESET = "\033[0m"
BODY_COLORS: list[str] = ['🟨 ', '🟩 ', '🟦 ', '⬜ ']
MASK_COLOR = random.choice(BODY_COLORS)

class Grid:
    """Rectangular grid of cells for maze generation."""

    def __init__(self, rows: int, columns: int) -> None:
        """Create the grid and link each cell to its neighbours."""
        self.rows = rows
        self.columns = columns
        self.size = self.rows * self.columns
        self.grid = self._prepare_grid()
        self._configure_cells()
        self.distances = None
        self.cell_start = None
        self.path = []
        self.path_start = None
        self.path_end = None

    def _prepare_grid(self) -> list[list[Cell]]:
        """Create and return a 2D list of cells."""
        return [
            [Cell(r, c) for c in range(self.columns)]
            for r in range(self.rows)
        ]

    def _configure_cells(self) -> None:
        """Assign each cell references to its four neighbours (north/east/south/west)."""
        for row in self.grid:
            for cell in row:
                if cell.masked:
                    continue
                r, c = cell.row, cell.column
                def _active(neighbor):
                    if neighbor and not neighbor.masked:
                        return neighbor 
                    else:
                        return None
                cell.north = _active(self.get_cell(r - 1, c))
                cell.east  = _active(self.get_cell(r, c + 1))
                cell.south = _active(self.get_cell(r + 1, c))
                cell.west  = _active(self.get_cell(r, c - 1))

    @property
    def real_size(self) -> int:
        return sum(1 for row in self.grid for cell in row if not cell.masked)

    def get_cell(self, row: int, column: int) -> Cell | None:
        """Return the cell at (row, column), or None if out of bounds."""
        if row not in range(self.rows):
            return None
        if column not in range(self.columns):
            return None
        return self.grid[row][column]

    # def delete_cell(self, row: int, column: int) -> None:
    #     for r in self.grid:
    #         for cell in r:
    #             if (cell.row, cell.column) == (row, column):
    #                 cell.row = None
    #                 cell.column = None

    # def to_s(self) -> str:
    #     """Return the maze as a printable string."""
    #     output = "+" + "---+" * self.columns + "\n"

    #     for row in self.grid:
    #         top    = "|"
    #         bottom = "+"

    #         for cell in row:
    #             if cell is None:
    #                 cell = Cell(-1, -1)

    #             # Right boundary: open passage if linked east, wall otherwise
    #             east_open = cell.east is not None and cell.is_linked(cell.east)
    #             top += "   " + (" " if east_open else "|")

    #             # Bottom boundary: open passage if linked south, wall otherwise
    #             south_open = cell.south is not None and cell.is_linked(cell.south)
    #             bottom += ("   " if south_open else "---") + "+"

    #         output += top + "\n"
    #         output += bottom + "\n"

    #     return output

    def to_s(self) -> str:
        output = YELLOW + " " + "━━━━" * self.columns + "\n" + RESET

        for row in self.grid:
            top = YELLOW + "┃" + RESET
            bottom = YELLOW + "┃" + RESET

            for cell in row:
                # mostra coordinate dentro la cella
                # body = f"{cell.row},{cell.column}"
                
                if cell in self.path:
                    if cell == self.path_start:
                        body = GREEN + " S " + RESET
                    elif cell == self.path_end:
                        body = GREEN + " E " + RESET
                    else:
                        body =  '🟥 '
                elif cell.is_start:
                    body = GREEN + " S " + RESET
                elif cell.is_end:
                    body = GREEN + " E " + RESET
                elif self.distances:
                    key = cell

                    if key in self.distances:
                        value = str(self.distances[key])
                        body = (" " + value)[-2:] + " "
                    else:
                        body = "   "
                else:
                    body = "   "
                
                if cell.masked:
                    body = MASK_COLOR
                
                # else:
                # bordo est
                east_open = cell.east is not None and cell.is_linked(cell.east)
                top += body + (YELLOW + " " + RESET if east_open else YELLOW + "┃" + RESET)

                # bordo sud
                south_open = cell.south is not None and cell.is_linked(cell.south)
                bottom += (YELLOW + "   " + RESET if south_open else YELLOW + "━━━" + RESET) + YELLOW + "━" + RESET

            

            output += top + "\n"
            output += bottom + "\n"

        return output
    
    def animate_path(self, path: list[Cell]):
        self.path_start = self.get_start()
        self.path_end = self.get_end()
        for i in range(1, len(path) + 1):
            self.path = path[:i]
            os.system("clear")
            print(self.to_s())
            sleep(0.05)

    def get_start(self) -> Cell | None:
        for row in self.grid:
            for cell in row:
                if cell.is_start:
                    return cell

    def get_end(self) -> Cell | None:
        for row in self.grid:
            for cell in row:
                if cell.is_end:
                    return cell          

if __name__ == "__main__":
    from binary_tree import BinaryTree
    from hunt_kill import Killer
    grid = Grid(15, 15)
    BinaryTree.on(grid)
    # Killer.on(grid)
    print(grid.to_s())
