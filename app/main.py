from planner import suggest_level

distance = float(input("Enter trek distance (km): "))
result = suggest_level(distance)

print("Difficulty:", result)