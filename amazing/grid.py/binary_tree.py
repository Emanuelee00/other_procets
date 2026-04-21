from grid import Grid
import random


class BinaryTree:
    @staticmethod
    def on(grid: Grid) -> Grid:
        for cell in (cell for row in grid.grid for cell in row):
            neighbors = []
            if cell.north:
                neighbors.append(cell.north)
            if cell.east:
                neighbors.append(cell.east)

            if neighbors:
                neighbor = random.choice(neighbors)
                cell.link(neighbor)

        return grid
