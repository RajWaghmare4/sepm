#PNP scheduling
n=int(input("Enter number of processes: "))
p=[[f"P{i+1}",int(input(f"Arrival Time of P{i+1}: ")),int(input(f"Burst Time of P{i+1}: ")),int(input(f"Priority of P{i+1} (lower number = higher priority): "))] for i in range(n)]
t=0;done=0;vis=[False]*n;R=[]
while done<n:
    cand=[i for i in range(n) if not vis[i] and p[i][1]<=t]
    if not cand:
        t=min(p[i][1] for i in range(n) if not vis[i]);continue
    i=min(cand,key=lambda x:(p[x][3],p[x][1]))
    name,at,bt,pr=p[i];ct=t+bt;tat=ct-at;wt=tat-bt;rt=wt;pen=round(tat/bt,2)
    R.append([name,at,bt,pr,ct,tat,wt,rt,pen]);vis[i]=True;done+=1;t=ct

print("\nProcess | AT | BT | Priority | CT | TAT | WT | RT | PR")
for r in R:print(f"{r[0]:7} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]}")
tot=R[-1][4];tp=round(n/tot,4);avg=lambda k:sum(r[k] for r in R)/n
print(f"\nAverage TAT : {avg(5):.2f}\nAverage WT  : {avg(6):.2f}\nAverage RT  : {avg(7):.2f}\nAverage PR  : {avg(8):.2f}\nThroughput  : {tp} processes/unit time")
