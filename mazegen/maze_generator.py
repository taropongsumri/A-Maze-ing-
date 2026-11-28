class Maze:
    class Cell:
        def __init__(self):
            self.walls = {
                "top": True,
                "bottom": True,
                "left": True,
                "right": True
            }
            self.visited = False

    def __init__(self, rows: int, collums: int):
        self.grid: list[list] = []
        for i in range(rows):
            row: list[Maze.Cell] = []
            for j in range(collums):
                row.append(Maze.Cell())