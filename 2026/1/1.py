import sys
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent


def parse(text: str):
    """Turn raw puzzle text into a useful data structure."""
    lines = text.strip().splitlines()

    freq = {}

    for n in lines:
        n = int(n)
        # if n not in freq:
        #     freq[n] = 0
        # freq[n] += 1
        freq[n] = freq.get(n, 0) + 1 # pythonic
    return freq

'''
top 3 frequent IDs
-> count ids, then sort by freq -> return product of top 3 most freq id's
get freq count in dict key=id, val=freq
    but then I can't sort by freq and get id
        use sorted with key, or Counter
'''
def part1(data):
    sorted_data = sorted(data, key=data.get, reverse=True) # creates new list

    # sorted_data = Counter(data).most_common(3) # counter to sort values and keep k,v tuples -> [(id, count), ...]
    # result is tuple, so need to return sorted_data[0][0] * ...


    return sorted_data[0] * sorted_data[1] * sorted_data[2] # no safety check if len(freq) is < 3


def part2(data):
    sorted_data = sorted(data, key=data.get)

    return sorted_data[0] * sorted_data[1] * sorted_data[2]


EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "ex":
        text = EXAMPLE
    else:
        text = (HERE / "input").read_text()

    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
