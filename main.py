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


def half_inputs(grid, width, start, end):
    if not width & 1:
        following_width = width + 1
        padded = bytearray()
        for row in range(0, len(grid), width):
            padded.extend(grid[row:row + width])
            padded.append(35)
        start = (start // width) * following_width + start % width
        end = (end // width) * following_width + end % width
        grid = padded
        width = following_width
    black = int(grid[0::2].translate(BINARY).decode()[::-1], 2)
    white = int(grid[1::2].translate(BINARY).decode()[::-1], 2)
    return [black, white], width >> 1, start, end


def bits_two(grid, width, start, end):
    remaining, vertical, start, end = half_inputs(grid, width, start, end)
    first = 1 << (start >> 1)
    second = 1 << (end >> 1)
    first_parity = start & 1
    second_parity = end & 1
    remaining[first_parity] ^= first
    remaining[second_parity] ^= second
    distance = 0
    while first and second:
        distance += 1
        if first_parity:
            expanded = first | (first << 1) | (first << (vertical + 1)) | (first >> vertical)
        else:
            expanded = first | (first >> 1) | (first << vertical) | (first >> (vertical + 1))
        if first_parity != second_parity and expanded & second:
            return distance
        first_parity ^= 1
        following = expanded & remaining[first_parity]
        remaining[first_parity] ^= following
        first, second = second, following
        first_parity, second_parity = second_parity, first_parity
    return -1


def half_continue(grid, width, frontier, end, distance):
    remaining, vertical, _, end = half_inputs(grid, width, frontier[0], end)
    new_width = width + 1 if not width & 1 else width
    position = (frontier[0] // width) * new_width + frontier[0] % width
    parity = position & 1
    target_parity = end & 1
    target = 1 << (end >> 1)
    following = 0
    for position in frontier:
        position = (position // width) * new_width + position % width
        following |= 1 << (position >> 1)
    while following:
        distance += 1
        if parity:
            expanded = following | (following << 1) | (following << (vertical + 1)) | (following >> vertical)
        else:
            expanded = following | (following >> 1) | (following << vertical) | (following >> (vertical + 1))
        parity ^= 1
        following = expanded & remaining[parity]
        if parity == target_parity and following & target:
            return distance
        remaining[parity] ^= following
    return -1


def walk(grid, width, start, end):
    start_degree = ((grid[start - 1] != 35) + (grid[start + 1] != 35) + (grid[start - width] != 35) + (grid[start + width] != 35))
    end_degree = ((grid[end - 1] != 35) + (grid[end + 1] != 35) + (grid[end - width] != 35) + (grid[end + width] != 35))
    if end_degree < start_degree:
        start, end = end, start
    grid[start] = 35
    grid[end] = 46
    frontier = [start]
    distance = 0
    while frontier:
        if len(frontier) == 1:
            position = frontier[0]
            direction = 0
            while True:
                next_position = -1
                following = None
                if direction == 0:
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
                elif direction == 1 or direction == -1:
                    neighbor = position + direction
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
                else:
                    neighbor = position + direction
                    if grid[neighbor] == 46:
                        if neighbor == end:
                            return distance + 1
                        if next_position < 0:
                            next_position = neighbor
                        elif following is None:
                            following = [next_position, neighbor]
                        else:
                            following.append(neighbor)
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
                if following is None:
                    if next_position < 0:
                        return -1
                    grid[next_position] = 35
                    direction = next_position - position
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
            return half_continue(grid, width, frontier, end, distance)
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
