import gc

gc.disable()

import os


BINARY = bytes.maketrans(b"#SE.", b"0111")


def direct_path(grid, width, start, end):
    row_delta = end // width - start // width
    column_delta = end % width - start % width
    horizontal = 1 if column_delta > 0 else -1
    vertical = width if row_delta > 0 else -width
    horizontal_steps = abs(column_delta)
    vertical_steps = abs(row_delta)
    position = start
    for _ in range(horizontal_steps):
        position += horizontal
        if grid[position] == 35:
            break
    else:
        for _ in range(vertical_steps):
            position += vertical
            if grid[position] == 35:
                break
        else:
            return horizontal_steps + vertical_steps
    if not horizontal_steps or not vertical_steps:
        return None
    position = start
    for _ in range(vertical_steps):
        position += vertical
        if grid[position] == 35:
            break
    else:
        for _ in range(horizontal_steps):
            position += horizontal
            if grid[position] == 35:
                break
        else:
            return horizontal_steps + vertical_steps
    return None


def monotonic_path(grid, width, start, end):
    target_row = end // width
    target_column = end % width
    seen = bytearray(len(grid))
    seen[start] = 1
    stack = []
    position = start
    steps = 0
    while position != end and steps < 4096:
        steps += 1
        row = position // width
        column = position % width
        following = 0
        if column != target_column:
            neighbor = position + (1 if column < target_column else -1)
            if grid[neighbor] != 35 and not seen[neighbor]:
                following = neighbor
        if not following and row != target_row:
            neighbor = position + (width if row < target_row else -width)
            if grid[neighbor] != 35 and not seen[neighbor]:
                following = neighbor
        if following:
            seen[following] = 1
            stack.append(position)
            position = following
        elif stack:
            position = stack.pop()
        else:
            return None
    return abs(target_row - start // width) + abs(target_column - start % width) if position == end else None


def bits_two(grid, width, start, end):
    remaining = int(grid.translate(BINARY).decode()[::-1], 2)
    first = 1 << start
    second = 1 << end
    remaining ^= first | second
    distance = 0
    while first and second:
        distance += 1
        expanded = (first << 1) | (first >> 1) | (first << width) | (first >> width)
        if expanded & second:
            return distance
        following = expanded & remaining
        remaining ^= following
        first, second = second, following
    return -1


def walk(grid, width, start, end):
    start_degree = ((grid[start - 1] != 35) + (grid[start + 1] != 35) + (grid[start - width] != 35) + (grid[start + width] != 35))
    end_degree = ((grid[end - 1] != 35) + (grid[end + 1] != 35) + (grid[end - width] != 35) + (grid[end + width] != 35))
    if end_degree < start_degree:
        start, end = end, start
    grid[start] = 35
    grid[end] = 46
    frontier = [start]
    target = 1 << end
    distance = 0
    while frontier:
        if len(frontier) == 1:
            position = frontier[0]
            while True:
                next_position = -1
                following = None
                neighbor = position - 1
                if grid[neighbor] == 46:
                    if neighbor == end:
                        return distance + 1
                    if next_position < 0:
                        next_position = neighbor
                    elif following is None:
                        following = [next_position, neighbor]
                    else:
                        following.append(neighbor)
                neighbor = position + 1
                if grid[neighbor] == 46:
                    if neighbor == end:
                        return distance + 1
                    if next_position < 0:
                        next_position = neighbor
                    elif following is None:
                        following = [next_position, neighbor]
                    else:
                        following.append(neighbor)
                neighbor = position - width
                if grid[neighbor] == 46:
                    if neighbor == end:
                        return distance + 1
                    if next_position < 0:
                        next_position = neighbor
                    elif following is None:
                        following = [next_position, neighbor]
                    else:
                        following.append(neighbor)
                neighbor = position + width
                if grid[neighbor] == 46:
                    if neighbor == end:
                        return distance + 1
                    if next_position < 0:
                        next_position = neighbor
                    elif following is None:
                        following = [next_position, neighbor]
                    else:
                        following.append(neighbor)
                if following is None:
                    if next_position < 0:
                        return -1
                    grid[next_position] = 35
                    position = next_position
                    distance += 1
                else:
                    distance += 1
                    for position in following:
                        grid[position] = 35
                    frontier = following
                    break
            continue
        if len(frontier) >= 8:
            remaining = int(grid.translate(BINARY).decode()[::-1], 2)
            following = 0
            for position in frontier:
                following |= 1 << position
            while following:
                distance += 1
                following = ((following << 1) | (following >> 1) | (following << width) | (following >> width)) & remaining
                if following & target:
                    return distance
                remaining ^= following
            return -1
        distance += 1
        following = []
        append = following.append
        for position in frontier:
            neighbor = position - 1
            if grid[neighbor] == 46:
                if neighbor == end:
                    return distance
                grid[neighbor] = 35
                append(neighbor)
            neighbor = position + 1
            if grid[neighbor] == 46:
                if neighbor == end:
                    return distance
                grid[neighbor] = 35
                append(neighbor)
            neighbor = position - width
            if grid[neighbor] == 46:
                if neighbor == end:
                    return distance
                grid[neighbor] = 35
                append(neighbor)
            neighbor = position + width
            if grid[neighbor] == 46:
                if neighbor == end:
                    return distance
                grid[neighbor] = 35
                append(neighbor)
        frontier = following
    return -1


def solve_maze(grid, width, start, end):
    distance = direct_path(grid, width, start, end)
    if distance is not None:
        return distance
    if len(grid) > 8192:
        start_degree = ((grid[start - 1] != 35) + (grid[start + 1] != 35) + (grid[start - width] != 35) + (grid[start + width] != 35))
        end_degree = ((grid[end - 1] != 35) + (grid[end + 1] != 35) + (grid[end - width] != 35) + (grid[end + width] != 35))
        if start_degree > 1 and end_degree > 1:
            distance = monotonic_path(grid, width, start, end)
            if distance is not None:
                return distance
    if len(grid) <= 2048:
        start_degree = ((grid[start - 1] != 35) + (grid[start + 1] != 35) + (grid[start - width] != 35) + (grid[start + width] != 35))
        end_degree = ((grid[end - 1] != 35) + (grid[end + 1] != 35) + (grid[end - width] != 35) + (grid[end + width] != 35))
        if start_degree > 1 or end_degree > 1:
            return bits_two(grid, width, start, end)
    return walk(grid, width, start, end)


def solve(data):
    line_end = data.index(b"\n")
    count = int(data[:line_end])
    position = line_end + 1
    answers = []
    for _ in range(count):
        line_end = data.index(b"\n", position)
        rows, columns = map(int, data[position:line_end].split())
        position = line_end + 1
        width = columns + 2
        grid = bytearray(b"#" * width)
        start = end = 0
        for _ in range(rows):
            row = data[position:position + columns]
            position += columns + 1
            column = row.find(b"S")
            base = len(grid)
            if column >= 0:
                start = base + 1 + column
            column = row.find(b"E")
            if column >= 0:
                end = base + 1 + column
            grid.append(35)
            grid.extend(row)
            grid.append(35)
        grid.extend(b"#" * width)
        answers.append(str(solve_maze(grid, width, start, end)))
    return ("\n".join(answers) + "\n").encode()


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    descriptor = os.open(input_dir + "/" + name, os.O_RDONLY)
    data = os.read(descriptor, os.fstat(descriptor).st_size)
    os.close(descriptor)
    result = solve(data)
    descriptor = os.open(output_dir + "/" + name[:-3] + ".out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    position = 0
    while position < len(result):
        position += os.write(descriptor, result[position:])
    os.close(descriptor)
    os._exit(0)


if __name__ == "__main__":
    main()
