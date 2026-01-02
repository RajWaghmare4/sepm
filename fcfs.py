#FCFS scheduling
n=int(input("Enter number of processes: "))
procs=[(f"P{i+1}",int(input(f"Enter Arrival Time of P{i+1}: ")),int(input(f"Enter Burst Time of P{i+1}: "))) for i in range(n)]
procs.sort(key=lambda x:x[1])
t=0;R=[]
for name,at,bt in procs:
    if t<at: t=at
    ct=t+bt; tat=ct-at; wt=tat-bt; rt=wt; pr=round(tat/bt,2)
    R.append((name,at,bt,ct,tat,wt,rt,pr)); t=ct
tot=R[-1][3]; tp=round(n/tot,4); avg=lambda i: sum(r[i] for r in R)/n
print("\nFCFS Scheduling Results:")
print("Process | AT | BT | CT | TAT | WT | RT | Penalty Ratio")
for r in R: print(f"{r[0]:7} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]}")
print("\nAverages:")
print(f"Average Turnaround Time: {avg(4):.2f}")
print(f"Average Waiting Time:    {avg(5):.2f}")
print(f"Average Response Time:   {avg(6):.2f}")
print(f"Average Penalty Ratio:   {avg(7):.2f}")
print(f"Throughput:              {tp} processes/unit time")
