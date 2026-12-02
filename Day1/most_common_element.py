from pathlib import Path


def three_most_value(path: Path) -> int:
    hash_map = {}
    with open(path, "r") as file:
        for line in file:
            hash_map[line.strip()] = hash_map.get(line.strip(), 0) + 1

    three_most_value = sorted(
        hash_map.items(), key=lambda value: value[1], reverse=True
    )[:3]
    solution = [int(x[0]) for x in three_most_value]
    answer = 1
    for num in solution:
        answer *= num
    return answer


def three_least_value(path: Path) -> int:
    hash_map = {}
    with open(path, "r") as file:
        for line in file:
            hash_map[line.strip()] = hash_map.get(line.strip(), 0) + 1

    three_least_value = sorted(hash_map.items(), key=lambda value: value[1])[:3]
    solution = [int(x[0]) for x in three_least_value]
    answer = 1
    for num in solution:
        answer *= num
    return answer


path = Path("Day1/input.txt")

print(three_most_value(path=path))
print(three_least_value(path=path))
