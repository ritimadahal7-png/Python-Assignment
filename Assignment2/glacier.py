
# Glacier Lake Early Warning System

level = 17.2
rise = 0.3
hour = 0

warning_level = 20.0
danger_level = 24.0

warning_sent = False

while level < danger_level:

    hour += 1

    level += rise

    print(f"Hour {hour}: {level:.1f} m")


    if level >= warning_level and warning_sent == False:
        print("WARNING: level crossed 20.0 m - alert villages")
        warning_sent = True

  
    rise += 0.2


    if hour >= 48:
        print("Stopped after 48 hours")
        break

if level >= danger_level:
    print(f"DANGER level reached after {hour} hours - EVACUATE")
