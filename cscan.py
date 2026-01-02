#c scan
req=list(map(int,input("Enter disk requests (space-separated): ").split()))
head=int(input("Enter initial head position: "))
size=int(input("Enter disk size (max track number): "))

R=sorted([r for r in req if r>=head])
L=sorted([r for r in req if r<head])
seq=[]; cur=head; tot=0

for r in R:
    tot+=abs(r-cur); cur=r; seq.append(r)

if L:
    tot+=abs((size-1)-cur)    # move to end
    tot+=size-1               # jump end->0
    cur=0
    for r in L:
        tot+=abs(r-cur); cur=r; seq.append(r)

avg=round(tot/len(req),2)
print("\nC-SCAN Disk Scheduling")
print("Seek Sequence:", [head]+seq)
print("Total Head Movement:", tot)
print("Average Seek Length:", avg)
