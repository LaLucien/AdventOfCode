from functools import cmp_to_key
from itertools import cycle


DAY = 2
FILE = "test.txt"
FILE = "input.txt"

def getInput() :

    
    with open(f"2026/{DAY}/{FILE}", "r") as file:
        return file.read()


def solve1(input):
    position = 0
    distance = 0
    waypoints = cycle(['r', 'o', 'y', 'g', 'b', 'v'])
    
    _ = next(waypoints)
    for next_wp in input:
        
        distance += 1
        for wp in waypoints:     
            if next_wp == wp:
                break
            distance += 1
       
        

    return distance




def solve2(input):
    waypoints  =['o', 'y', 'g', 'b', 'v', 'r']
    counts = {wp: 0 for wp in waypoints}
    for wp in counts.keys():
        counts[wp] = input.count(wp)

    new_program = []
    for wp in reversed(waypoints):
        new_program.extend([wp] * counts[wp])

    return solve1(new_program)


if __name__ == "__main__":
    input = getInput()
    print(solve1(input))
    print(solve2(input))
