import time, json
print("WELCOME TO DM HELP")
name ={}
health_stats = {}
current_health = {}
CharacterACs = {}
max_spell_slots = {}
spell_slots_left = {}
enemy_catalog = {
    "Goblin":[7,15,-1,+2,+0,+0,-1,-1],
    "Skeleton":[13,13,+0,+2,+2,-2,-1,-3],
    "Zombie":[22,8,+1,-2,+3,-4,-2,-3],
    "Bandit":[11,12,-0,+1,+1,-0,-0,-0],
    "Kobold":[5,12,-2,+2,-1,-1,-2,-1],
    "Wolf":[11,13,+1,+2,+1,-4,+1,-2]
                 }
#count from zero
#data is stored in a format of [health,AC,strength modifier,dex modifier,consitution modifier,intelligence modifier,wisdom modifier, Charisma modifier]
numofc = 0

def initCharacterStats(charactername):
    while True:
        health = input("What is the maximum health of " + charactername + "?\n").strip()
        try:
            health = int(health)
        except:
            pass
        try:
            if health > 0:
                    break
        except:
            print("Enter a whole non zero number")
    while True:
        armorclass = input("What is the AC of " + charactername + "?\n").strip()
        try:
            armorclass = int(armorclass)
        except:
            pass
        try:
            if armorclass > 0:
                break
        except:
            print("Enter a whole non zero number")
    while True:
        spell = input("How many spell slots does", charactername, "have?\n").strip()
        try:
            spell = int(armorclass)
        except:
            pass
        try:
            if spell > 0:
                break                 
        except:
            print("Enter a whole non zero number")
    health_stats[charactername] = health
    CharacterACs[charactername] = armorclass
    current_health[charactername] = health
def initCharacterName(characternum):
    while True:
        charactername = input("What is the name of player " + characternum + "?\n").title().strip()
        if charactername != "":
            name[charactername] = characternum
            initCharacterStats(charactername)
            break
        else:
            print("Enter a valid name")

while True:
    numrequested = input("How many players are in your campaign?\n").strip()
    try:
        numrequested = int(numrequested)
    except:
        pass
    try:
        if numrequested > 0:
            break
    except:
        print("Enter a whole non zero number")

while numofc < numrequested:
    numofc += 1
    initCharacterName(str(numofc))

while True:
    reply = input("What do you want to do?\n").strip().title()
    match reply:
        case "Maximum Health":
            for x,y in health_stats.items():
                print(x + "'s maximum health is",y)
        case "Current Health":
                    for x,y in current_health.items():
                        print(x + "'s current health is",y)
        case "Name Change":
              while True:
                    prev = input("choose a player name to modify\n").strip().title()
                    if prev in name.keys():
                        new = input("⬇ Type new name below ⬇\n")
                        name[new] = name.pop(prev)
                        break
                    else:
                        print("choose a valid player name, current player names are listed below")
                        time.sleep(0.5)
                        for x in name.keys():
                            print(x)
                            time.sleep(0.5)
                              
        case "Help":
            print("Type help for help\ntype name change to change a players name\nType Current health for all character's current healths\nType maximum health for all character's maximum healths\nType AC for all character's ACs\ntype spell slots to see how many spell slots a player has left\ntype encounter to run an encounter")
        case "End":#put as last case
            stored_max_health = json.dump(health_stats)
            break
        case _:
            print("Enter applicable action. Type help for a list of applicable actions")