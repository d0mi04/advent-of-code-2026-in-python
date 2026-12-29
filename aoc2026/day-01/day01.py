from pathlib import Path
from heapq import nlargest, nsmallest
from math import prod

def count_ids(path: Path) -> dict[int, int]:
    counts: dict[int, int] = {}

    with path.open(encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            container_id = int(line)
            counts[container_id] = counts.get(container_id, 0) + 1

    return counts

def solve_part1(counts: dict[int, int]) -> int:
    if len(counts) < 3:
        raise ValueError("Expected at least three distinct container IDs.")

    most_common = nlargest(
        3,
        counts.items(),
        key=lambda item: item[1],
    )

    return prod(container_id for container_id, _ in most_common)

def solve_part2(counts: dict[int, int]) -> int:
    if len(counts) < 3:
        raise ValueError("Expected at least three distinct container IDs.")

    least_common = nsmallest(
        3,
        counts.items(),
        key=lambda item: item[1],
    )

    return prod(container_id for container_id, _ in least_common)

def main() -> None:
    input_path = Path(__file__).resolve().parent.parent / "inputs" / "input-day-01.txt"
    counts = count_ids(input_path)

    result = solve_part1(counts)
    print(result)

    result = solve_part2(counts)
    print(result)


if __name__ == "__main__":
    main()
