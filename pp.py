#PP scheduling
n=int(input("Enter number of processes: "))
p=[[f"P{i+1}",int(input(f"Arrival Time of P{i+1}: ")),int(input(f"Burst Time of P{i+1}: ")),int(input(f"Priority of P{i+1} (lower number = higher priority): "))] for i in range(n)]
rem=[x[2] for x in p];comp=[0]*n;resp=[-1]*n;t=0;done=0;R=[]
while done<n:
    idx=-1;best=float('inf')
    for i in range(n):
        if p[i][1]<=t and rem[i]>0:
            if p[i][3]<best or (p[i][3]==best and (idx==-1 or p[i][1]<p[idx][1])): best=p[i][3]; idx=i
    if idx==-1:
        t+=1; continue
    if resp[idx]==-1: resp[idx]=t-p[idx][1]
    rem[idx]-=1; t+=1
    if rem[idx]==0: comp[idx]=t; done+=1

for i in range(n):
    name,at,bt,pr=p[i]; ct=comp[i]; tat=ct-at; wt=tat-bt; rt=resp[i]; pen=round(tat/bt,2)
    R.append([name,at,bt,pr,ct,tat,wt,rt,pen])

print("\nProcess | AT | BT | Priority | CT | TAT | WT | RT | PR")
for r in R: print(f"{r[0]:7} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]}")
tot=max(comp); tp=round(n/tot,4); avg=lambda k: sum(x[k] for x in R)/n
print(f"\nAverage TAT : {avg(5):.2f}\nAverage WT  : {avg(6):.2f}\nAverage RT  : {avg(7):.2f}\nAverage PR  : {avg(8):.2f}\nThroughput  : {tp} processes/unit time")
