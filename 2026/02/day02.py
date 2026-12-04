waypoints = 'roygbv'


def solve_part_one(program):

    total = 0
    pos_cur = 0

    for pos_inst in [waypoints.index(x) for x in program]:

        if pos_inst > pos_cur:
            distance = pos_inst - pos_cur
        else:
            distance = len(waypoints) - pos_cur + pos_inst

        pos_cur = pos_inst
        total += distance

    print(total)


def solve_part_two(program):

    inst_dict = dict.fromkeys(waypoints, 0)

    for i in program:
        inst_dict[i] += 1

    pos_cur = 0
    new_program = ''

    while list(inst_dict.values()) != len(waypoints) * [0]:
        # arrange the possible next instructions by distance in decreasing order
        pr_1 = list(waypoints[:pos_cur+1])
        pr_2 = list(waypoints[pos_cur+1:])
        pr_1.reverse()
        pr_2.reverse()
        priority = ''.join(pr_1) + ''.join(pr_2)

        for wp in priority:
            if inst_dict[wp]:
                pos_cur = waypoints.index(wp)
                inst_dict[wp] -= 1
                new_program += wp
                break

    solve_part_one(new_program)


if __name__ == '__main__':
    with open('input') as file:
        data = file.readline().rstrip()

    solve_part_one(data)
    solve_part_two(data)
