# FCFS Disk Scheduling
req = list(map(int, input("Enter disk requests (space-separated): ").split()))
head = int(input("Enter initial head position: "))

seq = [head] + req
tot = sum(abs(seq[i] - seq[i-1]) for i in range(1, len(seq)))
avg = round(tot / len(req), 2)

print("\nFCFS Disk Scheduling")
print("Seek Sequence:", seq)
print("Total Head Movement:", tot)
print("Average Seek Length:", avg)
