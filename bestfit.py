#bestfit
blocks=list(map(int,input().split()))
procs=list(map(int,input().split()))
alloc=[-1]*len(procs)

for i,p in enumerate(procs):
    best=-1
    for j,b in enumerate(blocks):
        if b>=p and (best==-1 or b<blocks[best]):
            best=j
    if best!=-1:
        alloc[i]=best
        blocks[best]-=p

print("\nBEST FIT ALLOCATION")
for i,p in enumerate(procs):
    print(f"Process {i} ({p}) → Block {alloc[i]}")
