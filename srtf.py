#SRTF scheduling
n=int(input("Enter number of processes: "))
p=[[f"P{i+1}",int(input(f"Enter Arrival Time of P{i+1}: ")),int(input(f"Enter Burst Time of P{i+1}: "))] for i in range(n)]
rem=[x[2] for x in p]; comp=[0]*n; resp=[-1]*n; t=completed=0; R=[]
while completed<n:
    idx=-1; mn=10**9
    for i in range(n):
        if p[i][1]<=t and rem[i]>0 and rem[i]<mn:
            mn=rem[i]; idx=i
    if idx==-1:
        t+=1; continue
    if resp[idx]==-1: resp[idx]=t-p[idx][1]
    rem[idx]-=1; t+=1
    if rem[idx]==0: comp[idx]=t; completed+=1

for i in range(n):
    name,at,bt=p[i]; ct=comp[i]; tat=ct-at; wt=tat-bt; rt=resp[i]; pr=round(tat/bt,2)
    R.append([name,at,bt,ct,tat,wt,rt,pr])

total_time=max(comp); throughput=round(n/total_time,4)
avg_tat=sum(r[4] for r in R)/n; avg_wt=sum(r[5] for r in R)/n; avg_rt=sum(r[6] for r in R)/n; avg_pr=sum(r[7] for r in R)/n

print("\nSJF Preemptive (SRTF) Results:")
print("Process | AT | BT | CT | TAT | WT | RT | PR")
for r in R: print(f"{r[0]:7} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]}")
print("\nAverages:")
print(f"Average Turnaround Time : {avg_tat:.2f}")
print(f"Average Waiting Time    : {avg_wt:.2f}")
print(f"Average Response Time   : {avg_rt:.2f}")
print(f"Average Penalty Ratio   : {avg_pr:.2f}")
print(f"Throughput              : {throughput} processes/unit time")
