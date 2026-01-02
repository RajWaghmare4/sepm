#worstfit
blocks=list(map(int,input().split()))
procs=list(map(int,input().split()))
alloc=[-1]*len(procs)

for i,p in enumerate(procs):
    worst=-1
    for j,b in enumerate(blocks):
        if b>=p and (worst==-1 or b>blocks[worst]):
            worst=j
    if worst!=-1:
        alloc[i]=worst
        blocks[worst]-=p

print("\nWORST FIT ALLOCATION")
for i,p in enumerate(procs):
    print(f"Process {i} ({p}) → Block {alloc[i]}")
