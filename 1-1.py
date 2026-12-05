import polars as pl


def mul_most_common(lst: list[int]) -> None:

    s = pl.Series("ints", lst)

    print(s.value_counts().sort("count", descending=True).limit(3)["ints"].product())


def main():

    try:
        with open("data/1.in", "r") as f:
            s = f.read()
            mul_most_common([int(x) for x in s.split()])
    except FileNotFoundError:
        lst = [
            57,
            57,
            55,
            57,
            76,
            78,
            57,
            45,
            43,
            78,
            43,
            76,
            43,
            78,
            57,
            45,
            57,
            76,
            43,
            43,
            76,
        ]
        mul_most_common(lst)


if __name__ == "__main__":
    main()
