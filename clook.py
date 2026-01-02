#c look
req=list(map(int,input("Enter disk requests (space-separated): ").split()))
head=int(input("Enter initial head position: "))
dir=input("Enter head direction (up/down): ").lower()

L=[r for r in req if r<head]; R=[r for r in req if r>=head]
L.sort(); R.sort()
seq=[]; cur=head; tot=0

if dir=="up":
    for r in R:
        tot+=abs(r-cur); cur=r; seq.append(r)
    if L:
        tot+=abs(L[0]-cur); cur=L[0]; seq.append(L[0])
        for r in L[1:]:
            tot+=abs(r-cur); cur=r; seq.append(r)
else:
    for r in reversed(L):
        tot+=abs(r-cur); cur=r; seq.append(r)
    if R:
        tot+=abs(R[-1]-cur); cur=R[-1]; seq.append(R[-1])
        for r in reversed(R[:-1]):
            tot+=abs(r-cur); cur=r; seq.append(r)

avg=round(tot/len(req),2)
print("\nC-LOOK Scheduling")
print("Seek Sequence:", [head]+seq)
print("Total Head Movement:", tot)
print("Average Seek Length:", avg)
