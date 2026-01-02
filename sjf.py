#SJF scheduling
n=int(input("Enter number of processes: "))
p=[[f"P{i+1}",int(input(f"Enter Arrival Time of P{i+1}: ")),int(input(f"Enter Burst Time of P{i+1}: "))] for i in range(n)]
t=comp=0;vis=[0]*n;R=[]
while comp<n:
    idx=-1;mn=10**9
    for i in range(n):
        if p[i][1]<=t and not vis[i] and p[i][2]<mn:
            mn=p[i][2]; idx=i
    if idx==-1:
        t+=1; continue
    name,at,bt=p[idx]; ct=t+bt; tat=ct-at; wt=tat-bt; rt=wt; pr=round(tat/bt,2)
    R.append([name,at,bt,ct,tat,wt,rt,pr]); vis[idx]=1; comp+=1; t=ct

tot=R[-1][3]; tp=round(n/tot,4); avg=lambda k: sum(r[k] for r in R)/n
print("\nSJF Non-Preemptive Results:")
print("Process | AT | BT | CT | TAT | WT | RT | PR")
for r in R: print(f"{r[0]:7} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]}")
print("\nAverages:")
print(f"Avg TAT: {avg(4):.2f}")
print(f"Avg WT:  {avg(5):.2f}")
print(f"Avg RT:  {avg(6):.2f}")
print(f"Avg PR:  {avg(7):.2f}")
print(f"Throughput: {tp}")
