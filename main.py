laps = 10
distance_per_lap = 400

total_distance = laps * distance_per_lap
print("Formula:", total_distance, "meters")

distance = 0
for i in range(laps):
    distance += distance_per_lap
print("Loop:", distance, "meters")

distance = 0
for lap in range(laps):
    for meter in range(distance_per_lap):
        distance += 1
print("Nested Loop:", distance, "meters")

formula_steps = 1
loop_steps = laps
nested_loop_steps = laps * distance_per_lap

print("\nStep Count")
print("Formula:", formula_steps)
print("Loop:", loop_steps)
print("Nested Loop:", nested_loop_steps)

print("\nComplexity")
print("Formula -> Time: O(1), Space: O(1)")
print("Loop -> Time: O(n), Space: O(1)")
print("Nested Loop -> Time: O(n × m), Space: O(1)")

print("\nMost Efficient: Formula Method")