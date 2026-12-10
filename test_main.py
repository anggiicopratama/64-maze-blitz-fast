import random
import unittest
from collections import deque
from pathlib import Path

from main import solve


def reference(mazes):
    answers = []
    for rows, columns, grid in mazes:
        start = end = None
        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == "S":
                    start = row, column
                elif grid[row][column] == "E":
                    end = row, column
        queue = deque([(start, 0)])
        seen = {start}
        answer = -1
        while queue:
            (row, column), distance = queue.popleft()
            if (row, column) == end:
                answer = distance
                break
            for nr, nc in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
                if 0 <= nr < rows and 0 <= nc < columns and grid[nr][nc] != "#" and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    queue.append(((nr, nc), distance + 1))
        answers.append(answer)
    return answers


def encode(mazes):
    parts = [str(len(mazes))]
    for rows, columns, grid in mazes:
        parts.append(f"{rows} {columns}")
        parts.extend(grid)
    return ("\n".join(parts) + "\n").encode()


def random_maze(rng, rows, columns):
    grid = [["#" if rng.random() < 0.38 else "." for _ in range(columns)] for _ in range(rows)]
    cells = [(row, column) for row in range(rows) for column in range(columns)]
    start, end = rng.sample(cells, 2)
    grid[start[0]][start[1]] = "S"
    grid[end[0]][end[1]] = "E"
    return rows, columns, ["".join(row) for row in grid]


class SolverTests(unittest.TestCase):
    def check(self, mazes):
        self.assertEqual(list(map(int, solve(encode(mazes)).split())), reference(mazes))

    def test_public_edges(self):
        kit = Path("../u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-kit/examples")
        data = (kit / "input/ex2-edges.in").read_bytes()
        expected = (kit / "reference/ex2-edges.out").read_bytes()
        self.assertEqual(solve(data), expected)

    def test_small_exhaustive_open_cells(self):
        for rows in range(2, 5):
            for columns in range(2, 5):
                cells = rows * columns
                for mask in range(1 << cells):
                    if mask.bit_count() < 2:
                        continue
                    open_cells = [index for index in range(cells) if mask >> index & 1]
                    start, end = open_cells[0], open_cells[-1]
                    grid = []
                    for row in range(rows):
                        line = []
                        for column in range(columns):
                            index = row * columns + column
                            line.append("." if mask >> index & 1 else "#")
                        grid.append(line)
                    grid[start // columns][start % columns] = "S"
                    grid[end // columns][end % columns] = "E"
                    self.check([(rows, columns, ["".join(row) for row in grid])])

    def test_random(self):
        rng = random.Random(20261210)
        for _ in range(500):
            mazes = [random_maze(rng, rng.randint(2, 25), rng.randint(2, 25)) for _ in range(rng.randint(1, 8))]
            self.check(mazes)


if __name__ == "__main__":
    unittest.main()
