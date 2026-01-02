#look
req=list(map(int,input().split()))
head=int(input())
dir=input().lower()
L=sorted([r for r in req if r<head]); R=sorted([r for r in req if r>=head])
seq=[]; cur=head; tot=0
if dir=="up":
    for r in R: tot+=abs(r-cur); cur=r; seq.append(r)
    for r in reversed(L): tot+=abs(r-cur); cur=r; seq.append(r)
else:
    for r in reversed(L): tot+=abs(r-cur); cur=r; seq.append(r)
    for r in R: tot+=abs(r-cur); cur=r; seq.append(r)
avg=round(tot/len(req),2)
print("\nLOOK Scheduling")
print("Seek Sequence:", [head]+seq)
print("Total Head Movement:", tot)
print("Average Seek Length:", avg)
