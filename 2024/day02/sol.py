import sys

def safe(levels):
    d = [b - a for a, b in zip(levels, levels[1:])]
    return all(1 <= x <= 3 for x in d) or all(-3 <= x <= -1 for x in d)

print(sum(safe(list(map(int, l.split()))) for l in sys.stdin))
