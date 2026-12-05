import polars as pl

seed = "roygbv"
ord = {v: i for i, v in enumerate(list(seed))}

print(ord)


def travel(prg: str) -> int:
    sum = 6 if prg[0] == "r" else ord[prg[0]]
    for i, cur in enumerate(prg[:-1]):
        cur_pos = ord[prg[i + 1]]
        prv_pos = ord[prg[i]]

        diff = cur_pos - prv_pos

        if cur_pos > prv_pos:
            sum += diff
        else:
            sum += 6 + diff
    return sum


def main():
    try:
        with open("data/2.in", "r") as f:
            s = f.read()
            print(s)
            print(travel(s[:-1]))
    except FileNotFoundError:
        for i in ["roygbv", "vbgyor", "vvvvvv", "obbvb"]:
            print(i, travel(i))


if __name__ == "__main__":
    main()
