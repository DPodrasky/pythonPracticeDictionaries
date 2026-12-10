specOps = [
    {
        "name": "Griffbasky",
        "position": "Gunner",
        "rank": "Sergeant",
        "health": 199
    },
    {
        "name": "Shadowfang",
        "position": "Sniper",
        "rank": "Corporal",
        "health": 100
    },
    {
        "name": "Nightclaw",
        "position": "Medic",
        "rank": "Lieutenant",
        "health": 100
    },
    {
        "name": "Ironclad",
        "position": "Engineer",
        "rank": "Captain",
        "health": 100
    }
]

print("Here are the current members of the special operations team: ")
for member in specOps:
    print(f"{member['rank']} {member['name']}: {member['position']}")
statusCheck = input("Check the health status of the team? (y/n): ")
statusCheck = statusCheck.lower()
if statusCheck == "y":
    for member in specOps:
        print(f"{member['rank']} {member['name']}: {member['health']}")
else:
    print("Health status check skipped.")

print("Nightclaw was injured.")
for member in specOps:
    if member["name"] == "Nightclaw":
        member["health"] -= 25
        break
print("Current health status of the team:")
for member in specOps:
    print(f"{member['rank']} {member['name']}: {member['health']}")
    



