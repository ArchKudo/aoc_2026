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
    .#...
    ....#
    .....
    #....
    ...#.
    """,
    """
    ..#..
    .....
    #...#
    .....
    ..#..
    """,
    """
    ....#..
    .......
    #......
    .......
    ......#
    .......
    ..#....
    """,
    """
    #..#..#
    .......
    .......
    #..#..#
    .......
    .......
    #..#..#
    """,
    """
    ..#....
    ....#..
    .#....#
    ...#...
    #....#.
    ..#....
    ....#..
    """,
    """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """,
    """
    #######
    #######
    #######
    #######
    #######
    #######
    #######
    """,
]


def sqrs(arr: np.ndarray) -> int:

    trees = np.argwhere(arr == 1)
    count = set()

    for i in range(len(trees)):
        for j in range(i + 1, len(trees)):
            cur = trees[i]
            adj = trees[j]

            dx = adj[0] - cur[0]
            dy = adj[1] - cur[1]

            v1 = np.array([-dy, dx])
            v2 = np.array([dy, -dx])

            c1 = np.array([cur + v1, adj + v1])
            c2 = np.array([cur + v2, adj + v2])

            if np.any(np.all(trees == c1[0], axis=1)) and np.any(
                np.all(trees == c1[1], axis=1)
            ):
                print("---1---")
                print(trees)
                print(f"c: {cur}, c': {adj}")
                print(f"dx: {dx}, dy: {dy}")
                print(f"v1: {v1}, v2: {v2}")
                print(f"c1: {c1}")

                sqr = tuple(
                    sorted([tuple(cur), tuple(adj), tuple(c1[0]), tuple(c1[1])])
                )
                print(sqr)

                count.add(sqr)

            if np.any(np.all(trees == c2[0], axis=1)) and np.any(
                np.all(trees == c2[1], axis=1)
            ):
                print("---2---")
                print(trees)
                print(f"dx: {dx}, dy: {dy}")
                print(f"v1: {v1}, v2: {v2}")
                print(f"c2: {c2}")

                sqr = tuple(
                    sorted([tuple(cur), tuple(adj), tuple(c2[0]), tuple(c2[1])])
                )
                print(sqr)

                count.add(sqr)

    return len(count)


def conv(naksha: str) -> np.ndarray:

    return np.array(
        [
            list(map(int, row.strip()))
            for row in naksha.translate(str.maketrans(".#", "01")).splitlines()
            if row.strip()
        ]
    )


def main():
    try:
        with open("data/3.in", "r") as f:
            print(sqrs(conv(f.read())))
    except FileNotFoundError:
        print(eg[7])
        print(conv(eg[7]))
        print(sqrs(conv(eg[7])))


if __name__ == "__main__":
    main()
