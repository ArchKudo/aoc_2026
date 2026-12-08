import re
from itertools import repeat

eg = """
    rgbrgbrgbr
    ?rv
    o??v???y
    ??bg?v??
    ??b?????
    ???
    ????oogv
    """


def chk(pttrn: str, label: str) -> bool:
    template = build(pttrn, label)
    match = re.fullmatch(label, template)

    return bool(match)


def build(pttrn: str, label: str) -> str:

    ll = len(label)
    lp = len(pttrn)

    full = "".join(repeat(pttrn, ll // lp + 1))[:ll]

    return full[:ll]


def inst(label: str) -> str:
    ll = len(label)
    lttrs = set(re.findall(r"\w", label)) or {"b"}

    pttrns = []

    for i in range(ll):
        if label[i] != ".":
            if len(pttrns) == 0:
                pttrns.append(label[i])
            else:
                pttrns = [pttrn + label[i] for pttrn in pttrns]

        if label[i] == ".":
            if len(pttrns) == 0:
                pttrns = list(lttrs)
            else:
                pttrns = [pttrn + lttr for pttrn in pttrns for lttr in lttrs]

        for pttrn in pttrns:
            if chk(pttrn, label):
                return pttrn

    return ""


def add(labels: list[str]) -> int:
    sum = 0
    for label in labels:
        sum += len(inst(label))

    return sum


def main():
    try:
        with open("data/4.in", "r") as f:
            lst = f.read().replace("?", ".").split()
            for i in lst:
                print(f"label: {i}\t\tpttrn:{inst(i)}")

            print(add(lst))
    except FileNotFoundError:
        lst = eg.replace("?", ".").split()
        # for i in lst:
        #     print(inst(i))
        print(lst[6])
        print(inst(lst[6]))

        # print(add(lst))


if __name__ == "__main__":
    main()
