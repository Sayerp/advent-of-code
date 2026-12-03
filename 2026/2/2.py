import sys
from pathlib import Path

HERE = Path(__file__).parent

MAPPING = {"r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5}


def parse(text: str):
    """Turn raw puzzle text into a useful data structure."""
    # lines = text.strip().split()
    # TODO: convert lines into whatever shape the puzzle needs
    return text # processing not needed for this question

def getDistance(curr: int, dest: int | None = None):
    if curr == dest:
        return 6
    elif curr < dest:
        return dest - curr
    else:
        end = 6 - curr
        return end + dest

'''
waypoitns repeat "r o y g b i v"
                  0 1 2 3 4 5 6
to get to same letter 
    eg. rr = 6
to get to any of the 7 letters = dest - curr
    eg. y to i = 5-2 = 3
to go to letter position < curr, wrap around = get dist to end, then get letter pos+1
    eg. g to o = 6 - 3 + 1+1 = 5

two pointer until second pointer goes out of bounds
'''
def part1(data):
    if len(data) == 0:
        return 0

    res = 6 if data[0] == "r" else MAPPING[data[0]]

    if len(data) == 1:
        return res
    
    ptr1 = 0
    ptr2 = 1

    while ptr2 < len(data):
        pos1 = MAPPING[data[ptr1]]
        pos2 = MAPPING[data[ptr2]]

        # if pos1 == pos2:
        #     res += 6
        # elif pos1 < pos2:
        #     dist = pos2 - pos1
        #     res += dist
        # else:
        #     end = 6 - pos1
        #     dist = end + pos2
        #     res += dist
        
        dist = getDistance(pos1, pos2)
        res += dist

        ptr1 += 1
        ptr2 += 1

    return res


'''
get freq of waypoints in one pass
do second pass, and get furthest point from freq dict, then subtract count 
'''
def part2(data):


    return None


EXAMPLE = """vrvbvg"""

def main():
    # Usage: python N.py        -> runs on the real input
    #        python N.py ex     -> runs on the example
    if len(sys.argv) > 1 and sys.argv[1] == "ex":
        text = EXAMPLE
    else:
        text = (HERE / "input").read_text()

    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
