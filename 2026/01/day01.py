def solve_part_one(ids, top=True):

    counts = dict.fromkeys(ids, 0)

    for i in ids:
        counts[i] += 1

    freqs = [int(x) for x in sorted(list(counts.keys()), key=lambda l: counts[l])]

    top_three = freqs[-3:] if top else freqs[:3]

    print(top_three[0] * top_three[1] * top_three[2])


def solve_part_two(ids, top=False):

    solve_part_one(ids, top)


if __name__ == '__main__':
    with open('input') as file:
        data = [x for x in file.read().splitlines()]

    solve_part_one(data)
    solve_part_two(data)
