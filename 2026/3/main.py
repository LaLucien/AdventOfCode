DAY = 3
FILE = "test.txt"
FILE = "input.txt"


def getInput():
    with open(f"2026/{DAY}/{FILE}", "r") as file:
        input = []
        for line in file.readlines():
            row = []
            for char in line.strip():
                row.append(char)
            input.append(row)
        return input


def solve1(input):
  
    side = len(input)
    squares = 0
    for i in range(side):
        for j in range(side):
            for k in range(1, min(side - i, side - j)):
                if input[i][j] == "#" and input[i+k][j] == "#" and input[i][j+k] == "#" and input[i+k][j+k] == "#":
                    squares += 1
    return squares


def solve2(input):

    return


if __name__ == "__main__":
    input = getInput()
    print(solve1(input))
    print(solve2(input))
