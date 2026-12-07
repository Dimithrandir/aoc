def get_shortest_sequence(barcode):

    n = len(barcode)
    # cycle all possible sequence lengths
    for i in range(n):
        # current sequence to check
        sequence = barcode[:i+1]
        m = len(sequence)
        # all the possible colors for each instruction
        a = [set(barcode[x::m]) for x in range(m)]
        # remove illegible colors (question marks)
        for j in range(len(a)):
            if '?' in a[j]:
                a[j].remove('?')
        # if more than 1 possible color is found for any instruction, continue
        if not (any(len(s) > 1 for s in a)):
            return m
    return n


def solve_part_one(barcodes):

    total = 0
    for barcode in barcodes:
        total += get_shortest_sequence(barcode)
    print(total)


def solve_part_two(barcodes):

    print(get_shortest_sequence(''.join(barcodes)))


if __name__ == '__main__':
    with open('input') as file:
        data = [x for x in file.read().splitlines()]

    solve_part_one(data)
    solve_part_two(data)
