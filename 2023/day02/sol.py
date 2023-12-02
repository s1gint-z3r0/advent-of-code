import sys
limits = {"red": 12, "green": 13, "blue": 14}
total = 0
for i, line in enumerate(sys.stdin, 1):
    game = line.split(":")[1]
    ok = all(int(n) <= limits[c]
             for draw in game.split(";")
             for n, c in (p.split() for p in draw.split(",")))
    total += i if ok else 0
print(total)
