import polars as pl

def mul_least_common(lst: list[int]) -> int:

    s = pl.Series("ints", lst)

    return (s.value_counts()
        .sort("count")
        .limit(3)
        ["ints"]
        .product())

def main():
    with open("data/1.in", "r") as f:
        lst = [int(x) for x in f.read().split()]
        print(mul_least_common(lst))

if __name__ == "__main__":
    main()