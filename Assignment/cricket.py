balls = "1 4 . W 6 wd 2 1 . 4 nb 1 . . W 6 1 lb2"

ball_list = balls.split()

score = 0
wickets = 0
extras = 0
fours = 0
sixes = 0
dots = 0
legal_balls = 0
boundary_runs = 0

for ball in ball_list:

    if ball == "wd":
        score += 1
        extras += 1
        continue

    elif ball == "nb":
        score += 1
        extras += 1
        continue

    elif ball == "W":
        wickets += 1

    elif ball == ".":
        dots += 1

    elif ball == "lb2":
        score += 2
        extras += 2

    else:
        runs = int(ball)
        score += runs

        if runs == 4:
            fours += 1
            boundary_runs += 4

        elif runs == 6:
            sixes += 1
            boundary_runs += 6

    legal_balls += 1

overs = legal_balls // 6
remaining_balls = legal_balls % 6

run_rate = score / (legal_balls / 6)
percentage = (boundary_runs / score) * 100

print("Score:", score, "/", wickets,
      "in", str(overs) + "." + str(remaining_balls), "overs")

print("Extras", extras,
      "Fours", fours,
      "Sixes", sixes,
      "Dot balls", dots)

print("Run rate:", round(run_rate, 2))
print("Boundary runs:", boundary_runs,
      "(" + str(round(percentage, 1)) + "% of total)")