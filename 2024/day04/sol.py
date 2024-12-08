import sys
g = [l.rstrip("\n") for l in sys.stdin]
R, C = len(g), len(g[0])
dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
def word(r, c, dr, dc):
    return "".join(g[r+dr*i][c+dc*i] for i in range(4)
                   if 0 <= r+dr*i < R and 0 <= c+dc*i < C)
print(sum(word(r, c, dr, dc) == "XMAS"
          for r in range(R) for c in range(C) for dr, dc in dirs))
