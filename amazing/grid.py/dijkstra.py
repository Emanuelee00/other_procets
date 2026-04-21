from cell import Cell
from grid import Grid
from hunt_kill import Killer

class Dijkstra:
    def __init__(self, root: Cell | None) -> None:
        self.root: Cell | None = root
        self.map: dict [Cell, int] = {}
    
    def calculate(self):
        
        start: Cell | None = self.root
        if start:
            self.map.update({start: 0})

        frontier = [self.root]
        while frontier:
            cell = frontier.pop()
            new_cells: set[Cell] = self._explore(cell)
            frontier += new_cells
            

    def _explore(self, cell: Cell) -> set[Cell]:
        current: int = self.map[cell]
        new_cells: set[Cell] = set()
        neighbors: set[Cell] = cell.links
        for neighbor in neighbors:
            explored_cell: Cell = neighbor
            if explored_cell not in self.map:
                self.map.update({explored_cell: current + 1})
                new_cells.add(explored_cell)

        return new_cells
    
    def path_to_end(self, end: Cell | None) -> list[Cell]:
        if end:
            path:list[Cell] = [end]
            current: Cell = end
            smallest = self.map[end]
            while current is not self.root:
                smallest = self.map[current] 
                neighbors: set[Cell] = current.links
                for neighbor in neighbors:
                    if self.map[neighbor] < smallest:
                        smallest = self.map[neighbor]
                        key = neighbor
                current = key
                path.append(key)
            if self.root:
                path.append(self.root)
        return path







if __name__ == "__main__":
          
    grid: Grid = Grid(15, 15)
    grid = Killer.on(grid)
    # dijkstra = Dijkstra(grid.get_start())
    # try:
    dijkstra = Dijkstra(grid.get_start())
    dijkstra.calculate()
    # grid.distances = dijkstra.map
    grid.path = dijkstra.path_to_end(grid.get_end())
    grid.animate_path(dijkstra.path_to_end(grid.get_end()))

    print(grid.to_s())
    # except Exception:
    print("Out of bounds")