from cell import Cell
from grid import Grid
from hunt_kill import Killer
from dijkstra import Dijkstra

class Mask:
    def __init__ (self, grid: Grid):
        self.grid: Grid = grid
        self.centre: Cell | None = grid.get_cell(round(grid.rows /2), round(grid.columns /2))

    def _get_coordinate(self) -> list[tuple [int, int]]:
        masked_cells: list[tuple [int, int]] = []
        if self.centre:
            masked_cells.append((self.centre.row -2, self.centre.column -3))
            masked_cells.append((self.centre.row -1, self.centre.column -3))
            masked_cells.append((self.centre.row -0, self.centre.column -3))
            masked_cells.append((self.centre.row -0, self.centre.column -2))
            masked_cells.append((self.centre.row -0, self.centre.column -1))
            masked_cells.append((self.centre.row +1, self.centre.column -1))
            masked_cells.append((self.centre.row +2, self.centre.column -1))

            masked_cells.append((self.centre.row -0, self.centre.column +1))
            masked_cells.append((self.centre.row -0, self.centre.column +2))
            masked_cells.append((self.centre.row -0, self.centre.column +3))

            masked_cells.append((self.centre.row -2, self.centre.column +1))
            masked_cells.append((self.centre.row -2, self.centre.column +2))
            masked_cells.append((self.centre.row -2, self.centre.column +3))

            masked_cells.append((self.centre.row +2, self.centre.column +1))
            masked_cells.append((self.centre.row +2, self.centre.column +2))
            masked_cells.append((self.centre.row +2, self.centre.column +3))

            masked_cells.append((self.centre.row -1, self.centre.column +3))
            masked_cells.append((self.centre.row +1, self.centre.column +1))
        return masked_cells

    def set_mask(self):
        for row in self.grid.grid:
            for cell in row:
                for coordinate in self._get_coordinate():
                    if (cell.row, cell.column) == coordinate:
                        cell.masked = True
        self.grid._configure_cells()
        return self.grid



    # def apply_mask(self) -> list[Cell]:

grid = Grid(20,20)


mask1 = Mask(grid)
mask1._get_coordinate()

grid = mask1.set_mask()

grid = Killer.on(grid)



try:
    start: Cell | None = grid.get_cell(0, 0)
    if start:
        start.is_start = True
    dijkstra = Dijkstra(start)

    dijkstra.calculate()
    # grid.distances = dijkstra.map
    grid.path = dijkstra.path_to_end(grid.get_end())
    grid.animate_path(dijkstra.path_to_end(grid.get_end()))
    # print(grid.to_s())
except Exception:
    print("Out of bounds")
# print(grid.to_s())

        
    #     masked_cells.append[(self.centre.row -3, self.centre.column -2)]

