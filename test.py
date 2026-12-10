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

print("The following are the members of the specOps team:")
for member in specOps:
    print(f"Name: {member["name"]}, Position: {member["position"]}")

print("Nightclaw was killed in action.")
for member in specOps:
    if member["name"] == "Nightclaw":
        specOps.remove(member)
        break
print("The updated specOps team is:")
for member in specOps:
    print(f"Name: {member['name']}, Position: {member['position']}")    
print("We have recruited a new medic!")
specOps.append({
    "name": "Frostbite",
    "position": "Medic",
    "rank": "Lieutenant",
    "health": 100
})
print("The updated specOps team is:")
for member in specOps:
    print(f"Name: {member['name']}, Position: {member['position']}")    

print("Ironclad was injured in action.")
for member in specOps:
    if member["name"] == "Ironclad":
        member["health"] -= 50
        break
print("The updated specOps team is:")
for member in specOps:
    print(f"Name: {member['name']}, Position: {member['position']}, Health: {member['health']}")
    



