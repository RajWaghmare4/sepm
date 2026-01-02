#SSTF disk
req=list(map(int,input().split()))
head=int(input())
seq=[head]; total=0; left=req[:]

while left:
    nxt=min(left,key=lambda x:abs(x-head))
    total+=abs(nxt-head); head=nxt
    seq.append(head); left.remove(nxt)

avg=round(total/len(req),2)
print("\nSSTF Disk Scheduling")
print("Seek Sequence:", seq)
print("Total Head Movement:", total)
print("Average Seek Length:", avg)
