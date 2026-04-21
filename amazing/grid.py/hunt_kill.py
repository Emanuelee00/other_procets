from grid import Grid
from random import shuffle, randint
from cell import Cell
# from typing import Tuple
from time import sleep
import os

class Killer:

    @staticmethod
    def random_current(grid: Grid) -> Cell | None:
        active_cells: list[tuple [int, int]] = []
        for row in grid.grid:
            for cell in row:
                if not cell.masked:
                    active_cells.append((cell.row, cell.column))
        row, col = active_cells[randint(0, len(active_cells) - 1)]
        return grid.get_cell(row, col)
        # return active_cells[randint(0, len(active_cells) - 1)]
    
    @staticmethod
    def make_new_neighbor(current_cell: Cell, visited: set [Cell]) -> Cell | None:
        neighbors = []
        neighbors = current_cell.get_neighbors()
        shuffle(neighbors)
        # [print(neighbor.row, neighbor.column) for neighbor in neighbors]
        for neighbor in neighbors:
                if neighbor not in visited:
                    return neighbor
        return None
    
    @staticmethod
    def kill(grid: Grid, current_cell: Cell, visited: set [Cell]) -> Cell:
        while True:
                visited.add(current_cell)
                new_neighbor = Killer.make_new_neighbor(current_cell, visited)
                if not new_neighbor:
                    break
                current_cell.link(new_neighbor)
                current_cell = new_neighbor
                # os.system("clear")
                # print(grid.to_s())
                # sleep(0.05)
                    # print(current_cell.row, current_cell.column)
        return current_cell

    @staticmethod
    def hunt(grid: Grid, visited: set [Cell]) -> Cell | None:
        for row in grid.grid:
            for cell in row:
                 if cell.masked:
                      continue
                 if cell not in visited:
                    #   print("a")
                      for neighbor in cell.get_neighbors():
                           if neighbor in visited:
                                cell.link(neighbor)
                                current_cell = cell
                                # print(f"Hunted: {current_cell.row, current_cell.column}")
                                return cell
        return None
        

    @staticmethod
    def on(grid: Grid) -> Grid:
        current_cell: Cell | None = Killer.random_current(grid)
        if current_cell:
            # current_cell.is_start = True
            # neighbors = []
            visited = set()
            print(current_cell.row, current_cell.column)
            # neighbors +=  current_cell.get_neighbors()
            
            while len(visited) < grid.real_size:
                current_cell = Killer.kill(grid, current_cell, visited)
                new_cell = Killer.hunt(grid, visited)
                if new_cell:
                    current_cell = new_cell
                else:
                    break
            current_cell.is_end = True
        # print()
        # [print(cell.row, cell.column) for cell in visited]

        # print(current_cell.row, current_cell.column)
        # print("CELL:", current_cell.row, current_cell.column)
        # print("IS SAME OBJECT:", current_cell is grid.grid[current_cell.row][current_cell.column])


        print("Visited:", len(visited))
        print("Total cells:", grid.size)
        return grid

        
if __name__ == "__main__":
    from grid import Grid

    grid = Grid(10, 10)

    grid = Killer.on(grid)
    # random_cell = Killer.random_current(grid)
    os.system("clear")
    print(grid.to_s())
    