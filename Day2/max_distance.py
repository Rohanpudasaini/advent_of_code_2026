COLORS = "roygbv"


def max_distance(code: str) -> int:
    hash_map = {}
    for char in code:
        if char in COLORS:  # skips '\n' and other junk
            hash_map[char] = hash_map.get(char, 0) + 1

    pos, total = 0, 0  # start at red
    remaining = sum(hash_map.values())

    while remaining > 0:
        # among colors still available, pick the one that moves us furthest
        best = max(
            (c for c in COLORS if hash_map.get(c, 0) > 0),
            key=lambda c: (COLORS.index(c) - pos - 1) % 6 + 1,
        )
        new_pos = COLORS.index(best)
        total += (new_pos - pos - 1) % 6 + 1
        hash_map[best] -= 1
        remaining -= 1
        pos = new_pos

    return total


with open("Day2/input.txt") as file:
    code = file.read().strip()
    print(max_distance(code))
