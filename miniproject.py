# AI-Based Nonogram Solver (Short Version)
UNKNOWN, EMPTY, FILLED = -1, 0, 1

def gen(clues, n):
    if not clues: return [[EMPTY]*n]
    res = []
    def dfs(i, pos, line):
        if i == len(clues):
            res.append(line+[EMPTY]*(n-len(line))); return
        for s in range(pos, n - clues[i] + 1):
            dfs(i+1, s+clues[i]+1, line+[EMPTY]*(s-len(line))+[FILLED]*clues[i])
    dfs(0, 0, [])
    return [r[:n] for r in res if len(r) == n]

def filt(poss, known): return [p for p in poss if all(k==-1 or k==v for k,v in zip(known,p))]
def inter(poss): return [p[0] if all(x==p[0] for x in p) else UNKNOWN for p in zip(*poss)]

class Nonogram:
    def __init__(s, R, C):
        s.R,s.C,s.rn,s.cn=R,C,len(R),len(C)
        s.g=[[UNKNOWN]*s.cn for _ in range(s.rn)]
        s.rd=[gen(R[i],s.cn) for i in range(s.rn)]
        s.cd=[gen(C[i],s.rn) for i in range(s.cn)]
    def prop(s):
        ch=True
        while ch:
            ch=False
            for r in range(s.rn):
                f=filt(s.rd[r],s.g[r])
                if not f: return False
                s.rd[r]=f; inters=inter(f)
                for c,v in enumerate(inters):
                    if v!=-1 and s.g[r][c]==-1: s.g[r][c]=v; ch=True
            for c in range(s.cn):
                col=[s.g[r][c] for r in range(s.rn)]
                f=filt(s.cd[c],col)
                if not f: return False
                s.cd[c]=f; inters=inter(f)
                for r,v in enumerate(inters):
                    if v!=-1 and s.g[r][c]==-1: s.g[r][c]=v; ch=True
        return True
    def sol(s):
        if not s.prop(): return None
        if all(-1 not in r for r in s.g): return s.g
        for r in range(s.rn):
            if len(s.rd[r])>1:
                for p in s.rd[r]:
                    t=Nonogram(s.R,s.C);t.g=[r[:] for r in s.g];t.g[r]=p
                    if (res:=t.sol()):return res
        return None

# Example
R=[[1],[3],[5],[3],[1]]
C=[[1],[3],[5],[3],[1]]
n=Nonogram(R,C)
ans=n.sol()
for row in ans: print(''.join('#' if x==1 else '.' for x in row))
