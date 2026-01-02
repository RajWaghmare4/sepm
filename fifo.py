# FIFO Page Replacement
pages = list(map(int, input("Enter page reference string (space-separated): ").split()))
cap = int(input("Enter number of frames: "))

frames = []
faults = 0

for p in pages:
    if p not in frames:
        faults += 1
        if len(frames) == cap:
            frames.pop(0)
        frames.append(p)

print("\nFIFO Page Replacement")
print("Total Page Faults:", faults)
print("Total Hits =", len(pages) - faults)
print("Final Frames:", frames)
