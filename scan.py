#scan
req=list(map(int,input("Enter disk requests (space-separated): ").split()))
head=int(input("Enter initial head position: "))
size=int(input("Enter disk size (max track number): "))
dir=input("Enter head direction (up/down): ").lower()

L=sorted([r for r in req if r<head])
R=sorted([r for r in req if r>=head])
seq=[]; cur=head; tot=0

if dir=="up":
    for r in R: tot+=abs(r-cur); cur=r; seq.append(r)
    tot+=abs((size-1)-cur); cur=size-1
    for r in reversed(L): tot+=abs(r-cur); cur=r; seq.append(r)
else:
    for r in reversed(L): tot+=abs(r-cur); cur=r; seq.append(r)
    tot+=abs(cur-0); cur=0
    for r in R: tot+=abs(r-cur); cur=r; seq.append(r)

avg=round(tot/len(req),2)
print("\nSCAN Disk Scheduling")
print("Seek Sequence:", [head]+seq)
print("Total Head Movement:", tot)
print("Average Seek Length:", avg)
