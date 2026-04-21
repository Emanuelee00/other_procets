from mlx.mlx import Mlx
from cell import Cell
from grid import Grid
from hunt_kill import Killer
from dijkstra import Dijkstra

CELL_SIZE   = 20
WALL_COLOR  = 0xFFFFFF
BG_COLOR    = 0x1A1A2E
PATH_COLOR  = 0x4466FF
START_COLOR = 0x00FF88
END_COLOR   = 0xFF4444


def draw_h(m, mlx, win, x1, x2, y, color):
    for x in range(x1, x2 + 1):
        m.mlx_pixel_put(mlx, win, x, y, color)


def draw_v(m, mlx, win, x, y1, y2, color):
    for y in range(y1, y2 + 1):
        m.mlx_pixel_put(mlx, win, x, y, color)


def fill_rect(m, mlx, win, x, y, w, h, color):
    for px in range(x, x + w):
        for py in range(y, y + h):
            m.mlx_pixel_put(mlx, win, px, py, color)


def draw_all(m, mlx, win, grid: Grid, path: list[Cell]):
    cs = CELL_SIZE
    path_set = set(path)

    for row in grid.grid:
        for cell in row:
            if cell.masked:
                continue
            x = cell.column * cs
            y = cell.row * cs

            if cell in path_set:
                color = START_COLOR if cell.is_start else (END_COLOR if cell.is_end else PATH_COLOR)
                fill_rect(m, mlx, win, x + 1, y + 1, cs - 2, cs - 2, color)

            if not cell.north or not cell.is_linked(cell.north):
                draw_h(m, mlx, win, x, x + cs, y, WALL_COLOR)
            if not cell.west or not cell.is_linked(cell.west):
                draw_v(m, mlx, win, x, y, y + cs, WALL_COLOR)
            if not cell.south or not cell.is_linked(cell.south):
                draw_h(m, mlx, win, x, x + cs, y + cs, WALL_COLOR)
            if not cell.east or not cell.is_linked(cell.east):
                draw_v(m, mlx, win, x + cs, y, y + cs, WALL_COLOR)


def on_key(keycode, param):
    m, mlx = param
    if keycode == 65307:
        m.mlx_loop_exit(mlx)


def on_loop(param):
    state, m, mlx, win, grid, path = param
    if not state['drawn']:
        state['drawn'] = True
        draw_all(m, mlx, win, grid, path)


if __name__ == "__main__":
    grid = Grid(20, 20)
    grid = Killer.on(grid)

    start = grid.get_start()
    if not start:
        start = grid.get_cell(0, 0)
        if start:
            start.is_start = True

    dijkstra = Dijkstra(start)
    dijkstra.calculate()
    path = dijkstra.path_to_end(grid.get_end())

    width  = grid.columns * CELL_SIZE + 1
    height = grid.rows    * CELL_SIZE + 1

    m   = Mlx()
    mlx = m.mlx_init()
    win = m.mlx_new_window(mlx, width, height, "A-maze-ing")

    state = {'drawn': False}
    param = (state, m, mlx, win, grid, path)

    m.mlx_loop_hook(mlx, on_loop, param)
    m.mlx_key_hook(win, on_key, (m, mlx))
    m.mlx_loop(mlx)
