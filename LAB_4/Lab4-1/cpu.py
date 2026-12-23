# FCFS (First-Come, First-Served) CPU Scheduling

# Process ID, Arrival Time, Burst Time, Priority
processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

# Sort processes according to Arrival Time
processes.sort(key=lambda x: x[1])

current_time = 0
total_wt = 0
total_tat = 0

print("FCFS")
print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

for process in processes:
    pid, at, bt, pr = process

    # Calculate Completion Time
    if current_time < at:
        current_time = at

    current_time += bt
    ct = current_time

    # Calculate Turnaround Time
    tat = ct - at

    # Calculate Waiting Time
    wt = tat - bt

    total_wt += wt
    total_tat += tat

    print(f"{pid}\t{at}\t{bt}\t{pr}\t{ct}\t{wt}\t{tat}")

# Calculate averages
n = len(processes)

avg_wt = total_wt / n
avg_tat = total_tat / n

print(f"\nAverage WT: {avg_wt:.2f}")
print(f"Average TAT: {avg_tat:.2f}")