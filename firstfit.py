#firstfit
blocks=list(map(int,input().split()))
procs=list(map(int,input().split()))
alloc=[-1]*len(procs)

for i,p in enumerate(procs):
    for j,b in enumerate(blocks):
        if b>=p:
            alloc[i]=j
            blocks[j]-=p
            break

print("\nFIRST FIT ALLOCATION")
for i,p in enumerate(procs):
    print(f"Process {i} ({p}) → Block {alloc[i]}")
