import sys

current_hour = None
total = 0
count = 0

for line in sys.stdin:
    hour, demand = line.strip().split("\t")
    demand = float(demand)

    if current_hour == hour:
        total += demand
        count += 1
    else:
        if current_hour:
            avg = total / count
            print(f"{current_hour}\t{avg}")

        current_hour = hour
        total = demand
        count = 1

if current_hour:
    avg = total / count
    print(f"{current_hour}\t{avg}")