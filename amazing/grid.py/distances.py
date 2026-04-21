# from cell import Cell
# from grid import Grid
# from hunt_kill import Killer

# class Distances:
#     def __init__(self, root: Cell) -> None:
#         self.root = root
#         self.map: dict [tuple[int, int], int] = {}
        
#     def calculate(self):
#         start = (self.root.row, self.root.column)
#         self.map[start] = 0

#         frontier = [self.root]

#         while frontier:
#             cell = frontier.pop(0)
#             new_cells = self._explore(cell)
#             frontier.extend(new_cells)

#     def _explore(self, cell: Cell):
#         current_distance = self.map[(cell.row, cell.column)]
#         new_cells = []

#         for neighbor in cell.links:
#             key = (neighbor.row, neighbor.column)

#             if key not in self.map:
#                 self.map[key] = current_distance + 1
#                 new_cells.append(neighbor)

#         return new_cells

# grid = Grid(10,10)


# grid = Killer.on(grid)

# # start = None

# # for row in grid.grid:
# #     for cell in row:
# #         if cell.is_start:
# #             start = cell
# #             break

# start = grid.get_cell(0,0)
# distances = Distances(start)
# distances.calculate()
# grid.distances = distances.map
# # print(distances.map)

# print(grid.to_s())