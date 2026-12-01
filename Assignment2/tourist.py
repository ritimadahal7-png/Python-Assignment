
# Tourist Destinations

# Given data
group_a = {"Kathmandu", "Pokhara", "Chitwan", "Lumbini"}

group_b = {"Kathmandu", "Pokhara", "Everest Base Camp", "Bandipur"}

group_c = {"Pokhara", "Rara Lake", "Lumbini"}

# 1. Places visited by A or B
a_or_b = group_a | group_b

# 2. Places visited by both A and B
both_a_b = group_a & group_b

# 3. Places visited only by A
only_a = group_a - group_b

# 4. Places visited by A or B, but not both
not_both = group_a ^ group_b

# 5. Places visited by all three groups
all_three = group_a & group_b & group_c

# Print results
print("A or B:", ", ".join(sorted(a_or_b)))
print("Both A and B:", ", ".join(sorted(both_a_b)))
print("Only A:", ", ".join(sorted(only_a)))
print("A or B, not both:", ", ".join(sorted(not_both)))
print("All three groups:", ", ".join(sorted(all_three)))

# Add Bandipur to group C
group_c.add("Bandipur")

# Check membership
print("Has group C visited Bandipur?", "Bandipur" in group_c)

# Count unique places
unique_places = group_a | group_b | group_c
print("Total unique places:", len(unique_places))
