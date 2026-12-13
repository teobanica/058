# Brute-force check of the degree 30 statements for the path cube in dimension 3.
# The group is Z_2*Z_2*Z_2 modulo the words which are trivial for every assignment
# of a,b,c to reflections of the path; it suffices to use the 3 assignments to
# consecutive reflections, one for each choice of the middle letter.
# Output: shortest relator length, number of relators and partitions of length 30,
# and the 3 moment differences 10, 6, 160030080.
import sys
from collections import defaultdict
sys.setrecursionlimit(10000)
# Delta = Z2*Z2*Z2 / (K_a & K_b & K_c), K_x = normal closure of [y,z] (x the middle reflection of a path of 3)
L="abc"
def push(stack, mid, letter):
    # group <a,b,c | the two letters other than mid commute>; stack alternates 'M' and bitmask ints
    s=list(stack)
    if letter==mid:
        if s and s[-1]=='M': s.pop()
        else: s.append('M')
    else:
        bit=1<<L.index(letter)
        if s and s[-1]!='M':
            t=s[-1]^bit
            if t==0: s.pop()
            else: s[-1]=t
        else: s.append(bit)
    return tuple(s)
def key(word):
    k=[]
    for mid in L:
        s=()
        for ch in word: s=push(s,mid,ch)
        k.append(s)
    return tuple(k)
H=15
table=defaultdict(list)
def dfs(word,stacks):
    table[stacks].append(word)
    if len(word)==H: return
    for ch in L:
        if word and word[-1]==ch: continue
        dfs(word+ch, tuple(push(stacks[i],L[i],ch) for i in range(3)))
dfs("",((),(),()))
best=10**9; rel30=set()
for k,ws in table.items():
    if len(ws)<2: continue
    for u in ws:
        for v in ws:
            if u==v: continue
            if u and v and u[-1]==v[-1]: continue
            n=len(u)+len(v)
            best=min(best,n)
            if n==30 and len(u)==15: rel30.add(u+v[::-1])
print("shortest reduced relator length:",best)
print("reduced relators of length 30:",len(rel30))
def part(w):
    seen={}; out=[]
    for ch in w:
        if ch not in seen: seen[ch]=len(seen)
        out.append(seen[ch])
    return tuple(out)
parts={part(w) for w in rel30}
print("partitions:",len(parts), "block counts:",{max(p)+1 for p in parts})
u="abacababcb"; s={'a':'c','c':'b','b':'a'}
su="".join(s[c] for c in u); ssu="".join(s[c] for c in su)
w=u+su+ssu
print(w, key(w)==((),(),()))
rots={part(w[j:]+w[:j]) for j in range(30)}
print("rotations give",len(rots),"partitions; equal to all:",rots==parts)
print("reversal among rotations:",part(w[::-1]) in rots)
# moments
def bal_alt(p):
    return all(sum(1 for i,x in enumerate(p) if x==b and i%2==0)==sum(1 for i,x in enumerate(p) if x==b and i%2==1) for b in set(p))
def bal_half(p):
    return all(sum(1 for i,x in enumerate(p) if x==b and i<15)==sum(1 for i,x in enumerate(p) if x==b and i>=15) for b in set(p))
from math import comb
print("alt:",sum(bal_alt(p) for p in parts),"half:",sum(bal_half(p) for p in parts))
tot=0
for p in parts:
    t=1
    for b in set(p): t*=comb(p.count(b),p.count(b)//2)
    tot+=t
print("sum over colorings:",tot)
