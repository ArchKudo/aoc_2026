from itertools import product
import re

eg = "[9] [*9] [/2] [1->9] [oct] [bksp]"
rl = "[*5] [oct] [7] [0->9] [bksp] [8] [1->9] [/3] [*6]"

"""
[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
"""

def op(cmd: str, cur: int) -> int:

    match cmd:
        case "bksp":
            return int(str(cur)[:-1] or 0)
        case "oct":
            return int(oct(cur)[2:])
        case c if '->' in c:
            l, r = c.split("->")
            return int(str(cur).replace(l, r))
        case c if '/' in c:
            return cur // int(c[1:])
        case c if '*' in c:
            return cur * int(c[1:])
        case c if c.isdigit():
            return int(str(cur) + c)

    print("No matches")
    return cur
    

def parse(cmds: tuple[str]) -> int:
    sum = int(cmds[0])

    for i in cmds[1:]:
        sum = op(i, sum)

    return sum

    

def agg(cmds: list[str]) -> int:
    n = len(cmds)

    fs = [cmd for cmd in cmds if re.fullmatch(r"\d+", cmd)]
    print(fs)

    valids = [(f, *p) for f in fs for x in range(0,3) for p in product(cmds, repeat=x)]

    tot = set()

    for cmd in valids:
        print(cmd, parse(cmd))
        tot.add(parse(cmd))

    print(tot)

    return sum(tot)

    

def main():
    try:
        with open("data/5.in", "r") as f:
            cmds = re.sub(r"\[|\]", "", f.read()).split()
            print(cmds)
            print(agg(cmds))
    except FileNotFoundError:
        cmds = re.sub(r"\[|\]", "", rl).split()
        print(cmds)
        print(agg(cmds))
        # print(str(9)[:-1] or 0)
        # print(op('bksp', 9))
        # print(op('oct', 123))
        # print(op('1->8', 101))
        # print(op('/7', 118))
        # print(op('/7', 16))
        # print(op('*11', 0))
        # print(op('*11', 123))
        # print(op('3', 0))
        
        # print(parse(('9', 'oct', 'bksp')))
        # print(parse(('9', '/2', '/2')))
        # print(parse(("9","/2",)))
        # print(parse(("9","oct","/2",)))
        # print(parse(("9","*9","bksp",)))
        # print(parse(("9",)))
        # print(parse(("9","oct",)))
        # print(parse(("9","oct","oct",)))
        # print(parse(("9","/2","*9",)))
        # print(parse(("9","*9","/2",)))
        # print(parse(("9","9","/2",)))
        # print(parse(("9","*9",)))
        # print(parse(("9","*9","1->9",)))
        # print(parse(("9","9",)))
        # print(parse(("9","oct","9",)))
        # print(parse(("9","*9","oct",)))
        # print(parse(("9","9","oct",)))
        # print(parse(("9","*9","*9",)))
        # print(parse(("9","*9","9",)))
        # print(parse(("9","9","*9",)))
        # print(parse(("9","9","9",)))
        
if __name__ == "__main__":
    main()