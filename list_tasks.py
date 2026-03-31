# 3. List

justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]

print(justice_league)

# 1
print("Count:", len(justice_league))

# 2
justice_league.extend(["Batgirl", "Nightwing"])
print(justice_league)

# 3
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print(justice_league)

# 4
justice_league.remove("Flash")
justice_league.insert(justice_league.index("Aquaman")+1, "Flash")
print(justice_league)

# 5
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print(justice_league)

# 6
justice_league.sort()
print(justice_league)
print("Leader:", justice_league[0])
