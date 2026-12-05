seed = "roygbv"
rear = "rvbgyo"
sord = {v: i for i, v in enumerate(list(seed))}
rord = {v: i for i, v in enumerate(list(rear))}


def trvl(prg: str) -> int:
    sort = "r" + "".join((sorted(prg, key=lambda x: rord[x])))
    sum = 0

    for i, cur in enumerate(sort[:-1]):
        cur_pos = sord[cur]
        nex_pos = sord[sort[i + 1]]
        diff = nex_pos - cur_pos

        if diff == 0:
            sum += 6
        elif diff > 0:
            sum += diff
        elif diff < 0:
            sum += 6 + diff

    return sum


def main():
    try:
        with open("data/2.in", "r") as f:
            print(trvl(f.read()[:-1]))
    except FileNotFoundError:
        for i in ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]:
            print(i, trvl(i))


if __name__ == "__main__":
    main()
