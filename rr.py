#RR Scheduling
n=int(input("Enter number of processes: "))
q=int(input("Enter Time Quantum: "))
p=[[f"P{i+1}",int(input(f"Arrival Time of P{i+1}: ")),int(input(f"Burst Time of P{i+1}: "))] for i in range(n)]
rem=[x[2] for x in p]; ct=[0]*n; rt=[-1]*n; t=done=0; R=[]
while done<n:
    ran=False
    for i in range(n):
        if p[i][1]<=t and rem[i]>0:
            ran=True
            if rt[i]==-1: rt[i]=t-p[i][1]
            if rem[i]>q:
                rem[i]-=q; t+=q
            else:
                t+=rem[i]; rem[i]=0; ct[i]=t; done+=1
    if not ran: t+=1

print("\nProcess | AT | BT | CT | TAT | WT | RT | PR")
res=[]
for i in range(n):
    name,at,bt=p[i]; tat=ct[i]-at; wt=tat-bt; pr=round(tat/bt,2)
    res.append([tat,wt,rt[i],pr])
    print(f"{name:7} | {at} | {bt} | {ct[i]} | {tat} | {wt} | {rt[i]} | {pr}")

avg=lambda k: sum(x[k] for x in res)/n
tp=round(n/max(ct),4)
print("\nAverages:")
print(f"Average TAT            : {avg(0):.2f}")
print(f"Average WT             : {avg(1):.2f}")
print(f"Average RT             : {avg(2):.2f}")
print(f"Average Penalty Ratio  : {avg(3):.2f}")
print(f"Throughput             : {tp} processes/unit time")
