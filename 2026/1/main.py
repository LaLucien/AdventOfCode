import math

DAY = 1
FILE = "test.txt"
FILE = "input.txt"


def getInput():

    with open(f"2026/{DAY}/{FILE}", "r") as file:
        return [int(x) for x in file.read().splitlines()]


def solve1(input):

    return math.prod(
        [
            number[0]
            for number in sorted(
                {number: input.count(number) for number in set(input)}.items(),
                key=lambda x: x[1],
                reverse=True,
            )[0:3]
        ]
    )


def solve2(input):

        return math.prod(
        [
            number[0]
            for number in sorted(
                {number: input.count(number) for number in set(input)}.items(),
                key=lambda x: x[1],
                reverse=False,
            )[0:3]
        ]
    )


if __name__ == "__main__":
    input = getInput()
    print(solve1(input))
    print(solve2(input))
