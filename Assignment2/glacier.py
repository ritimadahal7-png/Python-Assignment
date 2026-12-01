
# Glacier Lake Early Warning System

level = 17.2
rise = 0.3
hour = 0

warning_level = 20.0
danger_level = 24.0

warning_sent = False

# While loop
while level < danger_level:

    hour += 1

    # Increase lake level
    level += rise

    print(f"Hour {hour}: {level:.1f} m")

    # Check warning level
    if level >= warning_level and warning_sent == False:
        print("WARNING: level crossed 20.0 m - alert villages")
        warning_sent = True

    # Increase the rate of rise
    rise += 0.2

    # Stop after 48 hours
    if hour >= 48:
        print("Stopped after 48 hours")
        break

# Check danger level
if level >= danger_level:
    print(f"DANGER level reached after {hour} hours - EVACUATE")
