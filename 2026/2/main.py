from itertools import cycle

DAY = 2
FILE = "test.txt"
FILE = "input.txt"


def getInput():

    with open(f"2026/{DAY}/{FILE}", "r") as file:
        return file.read()


def solve1(input):
    distance = 0
    waypoints = cycle(["o", "y", "g", "b", "v", "r"])

    for next_wp in input:
        distance += 1
        for wp in waypoints:
            if next_wp == wp:
                break
            distance += 1

    return distance


def solve2(input):
    waypoints_order = ["o", "y", "g", "b", "v", "r"]
    wp_counts = {wp: input.count(wp) for wp in waypoints_order}

    new_program = []
    for wp in reversed(waypoints_order):
        new_program.extend([wp] * wp_counts[wp])

    return solve1(new_program)


if __name__ == "__main__":
    input = getInput()
    print(solve1(input))
    print(solve2(input))
