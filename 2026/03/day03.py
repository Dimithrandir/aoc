def solve_part_one(grid):

    # get the coordinates of every tree ('#' character) as a list of tuples
    trees = [(x, y) for x in range(len(grid)) for y in range(len(grid[x])) if grid[x][y] == '#']
    # get the coord. as a dict with x as keys and y as values for quick access
    trees_dict = {key: [y[1] for y in trees if y[0] == key] for key in [x[0] for x in trees]}

    count = 0

    for tree in trees:
        x_t = tree[0]
        y_t = tree[1]
        for y in trees_dict[x_t]:
            a = y - y_t
            if (a > 0 and
                y in trees_dict[x_t] and
                x_t + a in trees_dict.keys() and y_t in trees_dict[x_t + a] and
                x_t + a in trees_dict.keys() and y_t + a in trees_dict[x_t + a]):
                count += 1

    print(count)


def solve_part_two(grid):

    # get the coordinates of every tree ('#' character) as a list of tuples
    trees = [(x, y) for x in range(len(grid)) for y in range(len(grid[x])) if grid[x][y] == '#']
    # get the coord. as a dict with x as keys and y as values for quick access
    trees_dict = {key: [y[1] for y in trees if y[0] == key] for key in [x[0] for x in trees]}

    count = 0

    for tree in trees:
        x_t = tree[0]
        y_t = tree[1]
        for (x, y) in [(x, y) for x in trees_dict.keys() for y in trees_dict[x] if x >= x_t and y > y_t]:
            dx = x - x_t
            dy = y - y_t
            if (x + dy in trees_dict.keys() and y - dx in trees_dict[x + dy] and
                x_t + dy in trees_dict.keys() and y_t - dx in trees_dict[x_t + dy]):
                count += 1

    print(count)


if __name__ == '__main__':
    with open('input') as file:
        data = [x for x in file.read().splitlines()]

    solve_part_one(data)
    solve_part_two(data)
