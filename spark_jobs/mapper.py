import sys

next(sys.stdin)  # Skip header

for line in sys.stdin:
    data = line.strip().split(",")

    try:
        hour = data[7]   # Hour column
        demand = float(data[6])  # All_India_Demand

        print(f"{hour}\t{demand}")

    except:
        continue