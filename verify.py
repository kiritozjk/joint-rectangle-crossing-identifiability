from itertools import product, permutations
from collections import Counter, deque
from fractions import Fraction
from math import comb
import numpy as np
from scipy.optimize import linprog

def make_grid(b):
    d=len(b); words=[w for w in product(range(2),repeat=d) if sum(w)%2==0]; g=np.zeros((4*len(words),4*d+1),dtype=int)
    for i,w in enumerate(words):
        r=4*i+1;g[r,:]=1
        for j in range(d):
            c=4*j+1;u=int(b[j]==w[j]);g[r,c:c+2]=[u,1-u];g[r+1,c:c+2]=[1-u,u];g[r-1,c:c+3]=1
    return g

def cross(g):
    seen={(i,0) for i in range(g.shape[0]) if g[i,0]};q=deque(seen)
    while q:
        i,j=q.popleft()
        if j==g.shape[1]-1:return True
        for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
            if 0<=a<g.shape[0] and 0<=b<g.shape[1] and g[a,b] and (a,b) not in seen:seen.add((a,b));q.append((a,b))
    return False

def rect(g):
    h,w=g.shape;p=np.pad(g,((1,0),(1,0))).cumsum(0).cumsum(1)
    return tuple(int(p[b,d]-p[a,d]-p[b,c]+p[a,c]) for a in range(h) for b in range(a+1,h+1) for c in range(w) for d in range(c+1,w+1))
rows=[[],[]]
for b in product(range(2),repeat=3):
    g=make_grid(b);par=sum(b)%2
    assert g.sum()==88 and cross(g)==(par==0)
    assert sum(g[1,2:6])==3+b[0]-b[1] and g[1,9]==1-b[2]
    rows[par].append(rect(g))
assert len(rows[0][0])==12376 and all(Counter(a)==Counter(b) for a,b in zip(zip(*rows[0]),zip(*rows[1])))
for s in (2,3):
    d=2*s+1
    for b in product(range(2),repeat=d):
        g=make_grid(b);assert cross(g)==(sum(b)%2==0)
        v=sum(int(g[1,4*j+2:4*(j+1)+2].sum()) for j in range(0,d-1,2))+int(g[1,4*(d-1)+1])
        # Each paired-window has even parity for matched bits? Compare to all-zero reference instead.
        z=make_grid((0,)*d);v0=sum(int(z[1,4*j+2:4*(j+1)+2].sum()) for j in range(0,d-1,2))+int(z[1,4*(d-1)+1])
        assert (v-v0)%2==sum(b)%2
print('B08: 12376 rectangle laws; 8 maps; s=2,3 all 32+128 patterns, crossing and recovery PASS')

