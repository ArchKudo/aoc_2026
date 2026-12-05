import numpy as np

eg = [
    """
    #...#
    .....
    .....
    .....
    #...#
    """,
    """
    .#..#
    .....
    .....
    .#..#
    .....
    """,
    """
    .....
    .....
    .##..
    .##..
    .....
    """,
    """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """,
    """
    #..#
    .##.
    .##.
    #..#
    """,
    """
    #...#
    .....
    ..#.#
    .....
    #.#.#
    """,
    """
    #...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#
    """,
    """
    .##..
    .##.#
    .....
    #.##.
    ..##.
    """,
    """
    #.#.#
    .....
    #.#.#
    .....
    #.#.#
    """,
    """
    #####
    #####
    #####
    #####
    #####
    """,
]

"""
for hash in row
    check if other hash present and return dist
    for each dist check if the same exists vertically
    if yes sqrs += 1

- Does representing them as 0, 1 instead of #,. useful?
- O(n+m * j) ?
- Use rle to represent dots?
"""


def sqrs(arr: np.ndarray) -> int:

    trees = np.argwhere(arr == 1)
    # print(trees)

    count = 0

    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            cur = trees[i]
            dia = trees[j]

            dr = dia[0] - cur[0]
            dc = dia[1] - cur[1]

            if dr == dc and dr != 0:
                # print(cur, dia, dr, dc)
                r = np.array([cur[0], cur[1] + dr])
                d = np.array([cur[0] + dc, cur[1]])

                # print(r,d)

                if np.any(np.all(trees == r, axis=1)) and np.any(
                    np.all(trees == d, axis=1)
                ):
                    print(cur, dia, r, d, dr, dc)
                    count += 1

    return count


def conv(naksha: str) -> np.ndarray:

    return np.array(
        [
            list(map(int, row.strip()))
            for row in naksha.translate(str.maketrans("#.", "10")).splitlines()
            if row.strip()
        ]
    )


def main():
    try:
        with open("data/3.in", "r") as f:
            print(sqrs(conv(f.read())))
    except FileNotFoundError:
        print(eg[8])
        print(conv(eg[8]))
        print(sqrs(conv(eg[8])))


if __name__ == "__main__":
    main()
