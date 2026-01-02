# LRU Page Replacement
pages = list(map(int, input("Enter page reference string (space-separated): ").split()))
f = int(input("Enter number of frames: "))

frames = []
faults = 0

for p in pages:
    if p in frames:
        frames.remove(p)
    else:
        faults += 1
        if len(frames) == f:
            frames.pop(0)
    frames.append(p)

print("\nLRU Page Replacement")
print("Total Page Faults =", faults)
print("Total Hits =", len(pages) - faults)
print("Final Frames =", frames)
