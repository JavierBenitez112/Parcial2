from functools import lru_cache

keypad = [['1','2','3'],['4','5','6'],['7','8','9'],['*','0','#']]

def build_neighbors():
    pos = {}
    for i in range(4):
        for j in range(3):
            if keypad[i][j] not in ('*','#'):
                pos[keypad[i][j]] = (i,j)
    nbrs = {}
    for d,(r,c) in pos.items():
        nbrs[d] = [d]
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr,nc = r+dr, c+dc
            if 0<=nr<4 and 0<=nc<3 and keypad[nr][nc] not in ('*','#'):
                nbrs[d].append(keypad[nr][nc])
    return nbrs

NBRS = build_neighbors()

@lru_cache(maxsize=None)
def f(d, n):
    if n == 1: return 1
    return sum(f(v, n-1) for v in NBRS[d])

def total(n):
    return sum(f(d, n) for d in NBRS)

print("con n = 2, Total:", total(2))  
print("con n = 10, Total:", total(10)) 