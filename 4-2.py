"""
This one works differently from 4-1 by not computing the word sequences at all
For a given word
abcabcabcabc

It start with min pattern length = 1

Next it splits the label into 1 length chunks

Does an all vs all comparision between chunks if all are same between two chunks
return pattern length = 1

If chunks don't match try increment pattern length by one

"""

import re


def cmpw(a: str, b: str) -> bool:
    la = len(a)
    lb = len(b)
    ml = min(la, lb)

    for i in range(ml):
        if not (a[i] == b[i] or "?" in [a[i], b[i]]):
            return False

    return True


def cmpl(words: list[str]) -> bool:
    ll = len(words)
    for i in range(ll):
        for j in range(i + 1, ll):
            if not cmpw(words[i], words[j]):
                return False

    return True


def chk(label: str) -> int:
    lp = 1
    ll = len(label)

    while lp < ll:
        if cmpl([label[i : i + lp] for i in range(0, ll, lp)]):
            return lp

        lp += 1

    return ll


def main():
    try:
        with open("data/4.in", "r") as f:
            label = re.sub(r"\s", "", f.read())
            print(label)
            print(chk(label))
    except FileNotFoundError:
        label = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
        print(label)
        print(chk(label))


if __name__ == "__main__":
    main()
