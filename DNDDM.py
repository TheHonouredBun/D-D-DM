import time, random, sys, sqlite3
print("WELCOME TO DM HELP")
name ={}
character_stats = {}
max_spell_slots = {}
spell_slots_left = {}
enemyactions = {
    "Goblin":["Scimitar","Shortbow","Nimble Escape"],
    "Skeleton":["Shortsword","Shortbow"],
    "Zombie":["Zombie Slam","Undead Fortitude"],
    "Bandit":["Scimitar","Light Crossbow"],
    "Kobold":["Dagger","Sling", "Pack Tactics", "Sunlight Sensitivity"],
    "Wolf":["Bite","Pack Tactics"]
                }
ActionCatalog ={
    "Scimitar":"1d20 + STR or DEX mod + Proficency Bonus to hit, (1d6 + STR or DEX mods) slashing damage(can use either str or dex modifiers)",
    "Shortbow":"1d20 + DEX mod + Proficency Bonus to hit, (1d6 + DEX mod) piercing damage(use dex modifier for both attack and damage)",
    "Nimble Escape":"Lets you use either, disengage or hide as a bonus action",
    "Shortsword":"1d20 + STR or DEX mod + Proficency Bonus to hit, (1d6 + STR or DEX mods) piercing damage(can use either str or dex modifiers)",
    "Zombie Slam":"1d20 + STR mod + Proficency Bonus to hit, (1d6 + STR mod)",
    "Undead Fortitude":"Whenever damage would kill the zombie instead roll a constituition saving throw with the number needed for it to be succesful(DC) being 5 + total damage taken including overkill.if successful survies on 1 hp",
    "Light Crossbow":"1d20 + DEX mod + Proficency Bonus to hit, 1d8 Piercing + DEX mod. can only fire once per Action, Bonus Action, or Reaction",
    "Dagger":"1d20 + STR or DEX mod + Proficency Bonus to hit, (1d4 + STR or DEX mod), Lets you use dexterity for a thrown ranged attack",
    "Sling":"1d20 + DEX mod + Proficency Bonus to hit,(1d4 + DEX mod) bludgeoning damage",
    "Pack Tactics":"gains advantage on attack rolls while an ally is",
    "Sunlight Sensitivity":"Gives disadvantage for attack and sight based rolls while in direct sunlight or when the target is in direct sunlight",
    "Bite":"1d20 + STR or DEX mod + Proficency Bonus, damage dice depends on creature please use google\nNote from developer:im too tired to put every possible instance in this app"
                }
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
incombat =  {}
numofc = 0
d20 = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
d12 = [1,2,3,4,5,6,7,8,9,10,11,12]
d10 = [1,2,3,4,5,6,7,8,9,10]
d8 = [1,2,3,4,5,6,7,8]
d6 = [1,2,3,4,5,6]
d4 = [1,2,3,4]
characterinitative = {}
enemytags = {}

def rolld20():
    random.shuffle(d20)
    result = d20[1]
    print("You rolled a " + str(result))
    return(result)  
def rolld12():
    random.shuffle(d12)
    result = d12[1]
    print("You rolled a " + str(result))
    return(result)
def rolld10():
    random.shuffle(d10)
    result = d10[1]
    print("You rolled a " + str(result))
    return(result)
def rolld8():
    random.shuffle(d8)
    result = d8[1]
    print("You rolled a " + str(result))
    return(result)
def rolld6():
    random.shuffle(d6)
    result = d20[1]
    print("You rolled a " + str(result))
    return(result)
def rolld4():
    random.shuffle(d4)
    result = d4[1]
    print("You rolled a " + str(result))
    return(result)
def get_modifier_value(type,state,kind = "enemy"):
    match state:
        case "Positive" | "Negative":
            while True:
                modifier = input("What is the "+ type + " modifier for your " + kind + "\n").strip()
                try:
                    modifier = int(modifier)
                except:
                    pass
                try:
                    if modifier >= 0:
                        if modifier == 0:
                            print("Next time the modifier is a 0 choose Neutral but this time, I will let it slide")
                            return(+0)
                        else:
                            break
                except:
                    print("Enter a whole non zero number")  
        case "Neutral":
            return(+0)
    if state == "Positive":
        return(int("+" + str(modifier)))
    elif state == "Negative":
            return(int("-" + str(modifier)))
    else:
        pass
def add_to_action_catalog():
    while True:
        tempans =  input("What is the name of the action you are adding\n").strip().title()
        if tempans != "":
            break
        else:
            print("You got to name your action bro")
    while True:
        ans = input("what is " + tempans + " do?\n").strip().capitalize()
        if tempans != "":
            break
        else:
            print("there is no way you remember what" + tempans + "does without a description?")
    ActionCatalog[tempans] = ans
    return(tempans)
def enemys():
    while True:
        enemyname = input("what is your enemy's name\n").strip().title()
        if enemyname != "":
                print(enemyname)
                break
        elif enemyname == "Quit":
            return
        else:
            print("enter a name or type quit to exit")
    while True:
        enemyhealth = input("What is the maximum health for your enemy\n").strip()
        try:
            enemyhealth = int(enemyhealth)
        except:
            pass
        try:
            if enemyhealth > 0:
                break
        except:
            print("Enter a whole non zero number")
    while True:
            enemyAC = input("What is " + enemyname + "'s AC?\n").strip()
            try:
                enemyAC = int(enemyAC)
            except:
                pass
            try:
                if enemyAC > 0:
                    break
            except:
                print("Enter a whole non zero number")
    while True:
        tempans = input("Is the enemy's strength modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                strmod = get_modifier_value("strength",tempans)
                break 
            case _:
                print("enter a valid choice")
    while True:
        tempans = input("Is the enemy's dexterity modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                dexmod = get_modifier_value("dexterity",tempans)
                break 
            case _:
                print("enter a valid choice")
    while True:
        tempans = input("Is the enemy's constituition modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                conmod = get_modifier_value("constituition",tempans)
                break 
            case _:
                print("enter a valid choice")
    while True:
        tempans = input("Is the enemy's intelligence modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                intmod = get_modifier_value("intelligence",tempans)
                break 
            case _:
                print("enter a valid choice")        
    while True:
        tempans = input("Is the enemy's wisdom modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                wismod = get_modifier_value("wisdom",tempans)
                break 
            case _:
                print("enter a valid choice")
    while True:
        tempans = input("Is the enemy's charisma modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                chamod = get_modifier_value("charisma",tempans)
                break 
            case _:
                print("enter a valid choice")
    for x,y in enemy_catalog.items():
        print(x,y)
    while True:
        ans = input("how many actions does your " + enemyname + " have?\n").strip()
        try:
            ans = int(ans)
        except:
            pass
        try:
            if ans > 0:
                break            
        except:
            print("Enter a non zero whole number\nP.S. What's the point of an enemy that can't do anything")
    cnum = 0
    while cnum < ans:
        tempans = input("do you want to assign an existing action to the enemy or add a new one\nType 0 if you want to view a list of all currently defined enemy actions\nType 1 if you want to make a new action\nType 2 if you want to use an existing action\nType quit if you want to give up on making a new enemy").strip().capitalize()
        ragebait = 0
        while True:
            match tempans:
                case "0" | "1" | "2":
                    break
                case "Quit":
                    return
                case _:
                    if ragebait == 0:
                        print("Enter one of the acceptable responses listed")
                    elif ragebait == 1:
                        print("Enter one of the acceptable responses listed below")
                    elif ragebait == 2:
                        print("please enter one of the acceptable responses listed below")
                    elif ragebait > 5:
                        print("can you please enter one of the responses from below")
                    elif ragebait > 9:
                        print("ENTER A NUMBER OR IF YOU DONT WANT TO DO THIS TYPE Quit")
                    elif ragebait > 15:
                        print("you should enter a valid answer now")
                    else:
                        print("SHUT UP")
                        sys.exit()
                    ragebait += 1
        enemyactions[enemyname] = []
        if tempans == "0":
            for x,y in ActionCatalog.items():
                print(x,y)
        elif tempans == "1":
            ins = add_to_action_catalog()
            if ins in ActionCatalog.keys():
                enemyactions[enemyname].append(ins)
        else:
            while True:
                ins = input("What action do you want to assign to this enemy").strip().title()
                if ins in ActionCatalog.keys():
                    enemyactions[enemyname].append(ins)
                    

    enemy_catalog[enemyname] = [enemyhealth,enemyAC,strmod,dexmod,conmod,intmod,wismod,chamod]
def initCharacterStats(charactername):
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
        spell = input("How many spell slots does "+ charactername + " have?\n").strip()
        try:
            spell = int(armorclass)
        except:
            pass
        try:
            if spell > 0:
                break                 
        except:
            print("Enter a whole non zero number")
    while True:
        tempans = input("Is the character's strength modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                strmod = get_modifier_value("strength",tempans,"character")
                break 
            case _:
                print("enter a valid choice from negative, positive, or neutral")
    while True:
        tempans = input("Is the character's dexterity modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                dexmod = get_modifier_value("dexterity",tempans,"character")
                break 
            case _:
                print("enter a valid choice from negative, positive, or neutral")
    while True:
        tempans = input("Is the character's constituition modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                conmod = get_modifier_value("constituition",tempans,"character")
                break 
            case _:
                print("enter a valid choice from negative, positive, or neutral")
    while True:
        tempans = input("Is the character's intelligence modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                intmod = get_modifier_value("intelligence",tempans,"character")
                break 
            case _:
                print("enter a valid choice from negative, positive, or neutral")        
    while True:
        tempans = input("Is the character's wisdom modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                wismod = get_modifier_value("wisdom",tempans,"character")
                break 
            case _:
                print("enter a valid choice from negative, positive, or neutral")
    while True:
        tempans = input("Is the character's charisma modifier positive, negative or neutral?\n").strip().capitalize()
        match tempans:
            case "Positive" | "Negative" | "Neutral":
                chamod = get_modifier_value("charisma",tempans,"character")
                break 
            case _:
                print("enter a valid number")
    max_spell_slots[charactername] = spell
    spell_slots_left[charactername] = spell
    character_stats[charactername] = [armorclass,strmod,dexmod,conmod,intmod,wismod,chamod]
    for x,y in character_stats.items():
        print(x,y)
def initCharacterName(characternum):
    while True:
        charactername = input("What is the name of player " + characternum + "?\n").title().strip()
        if charactername != "":
            name[charactername] = characternum
            initCharacterStats(charactername)
            break
        else:
            print("Enter a valid name")
def combat():
    initativeorder = {}
    cnum = 0
    incombat = {}
    while True:
        enemynum = input("How many enemies are in combat?\n").strip()
        try:
            enemynum = int(enemynum)
        except:
            pass
        try:
            if enemynum > 0:
                break
        except:
            print("enter a whole non zero number")
    while cnum < enemynum: 
        enemytype = input("what is the type of the enemy " + str(cnum + 1) + "\n").strip().title()
        if enemytype in enemy_catalog:
            print("Valid enemy")
            while True:
                tag = input("type a easy to remember tag for this enemy for this combat like \"goblin 1\"\n").strip().title()
                if tag != "":
                    break
                print("type a tag for the enemy like \"goblin 1\"")
            incombat[tag] = enemy_catalog[enemytype]
            cnum += 1
            print(incombat)
        elif enemytype == "Quit":
            return
            #how are you a person
        else:
            print("type one of the following enemys or type quit to quit")
            time.sleep(0.5)
            for x in enemy_catalog.keys():
                print(x)
                time.sleep(0.3)
    print("ask your players to role for initative")
    while True:
        choice = input("do you want to roll for the enemy's initative or can the system do it for you\ntype 1 if you want to do it yourself\ntype 2 if you want the system to do it for you\n").strip().capitalize()
        if choice == "1" or choice == "2":
            break
        elif choice == "Quit":
            return
        else:
            print("type either 1 or 2. if you want to quit type quit")
            time.sleep(1)
    if choice == "2":
        rnum = 0
        for x in incombat.keys():
            key = x
            roll = rolld20()
            incombat[key].append(roll + incombat[key][3])
            rnum += 1
            initativeorder[roll + incombat[key][3]] = key
        print("generated initatives for " + str(rnum) + " enemy/enemies")
    else:
        for x in incombat.keys():
            key = x
            while True:
                    roll = input("what did you roll for initative for " + key + "?(just the roll from the dice)\n").strip()
                    try:
                        roll = int(roll)
                    except:
                        pass
                    try:
                        if roll > 0 and roll < 21:
                            break
                    except:
                        print("enter a valid result from a d20")
            incombat[key].append(roll + incombat[key][3])
            initativeorder[roll + character_stats[key][3]] = key
    print(r" _     _                             _                                _ _    _   _       _                         _     _ _       _   _             ")
    print(r"| |___| |_    _ _ ___ _ _ ___    ___| |___ _ _ ___ ___ ___    ___ ___| | |  | |_| |_ ___|_|___    ___ _ _ _ ___   |_|___|_| |_ ___| |_|_|_ _ ___ ___ ")
    print(r"| | -_|  _|  | | | . | | |  _|  | . | | .'| | | -_|  _|_ -|  |  _| . | | |  |  _|   | -_| |  _|  | . | | | |   |  | |   | |  _| .'|  _| | | | -_|_ -|")
    print(r"|_|___|_|    |_  |___|___|_|    |  _|_|__,|_  |___|_| |___|  |_| |___|_|_|  |_| |_|_|___|_|_|    |___|_____|_|_|  |_|_|_|_|_| |__,|_| |_|\_/|___|___|")
    print(r"             |___|              |_|       |___|                                                                                                      ")
    time.sleep(1)
    print("dont take that away from them")
    characterinitative = {}
    for x in character_stats.keys():
            key = x
            while True:
                roll = input("what did your player roll for initative for the character " + key + "?(just the roll from the dice)\n").strip()
                try:
                    roll = int(roll)
                except:
                    pass
                try:
                    if roll > 0 and roll < 21:
                        break
                except:
                    print("enter a vaid result from a d20")
            characterinitative[key] = (roll + character_stats[key][2])
            initativeorder[roll + character_stats[key][2]] = key
    print(initativeorder)
    initativeorder = dict(sorted(initativeorder.items(),reverse=True))
    print(initativeorder)
    for x,y in initativeorder.items():
        item = y
        print("Its " + item + "'s turn to act")
        if item in enemy_catalog.keys():
            print(item + " is an enemy")
            print("list of actions for " + item + " are listed below")
            for items in enemyactions[item]:
                print(items)
        while True:
            tempans = input("What do you want to do?(type help for a list of actions)\n").strip().title()
            match tempans:
                case "Help":
                    print("Type action catalog for a list of actions and what they do")
                    print("Type d20 to roll a d20")
                    print("Type d12 to roll a d12")
                    print("Type d10 to roll a d10")
                    print("Type d8 to roll a d8")
                    print("Type d6 to roll a d6")
                    print("Type d4 to roll a d4")
                    print("Type End turn to end the turn and go onto the next person")
                    print("Type End combat to end the combat and go back to the main menu")
                    print("Type search actions to search the action catalog for a specific action")
                    print("Type Saving throw to roll a saving throw")
                    print("Type modify enemy health to modify an enemy's health")
                    print("Type check hit to check if an attack would hit a player")
                case "Action Catalog":
                    for x,y in ActionCatalog.items():
                        print(x,y)
                case "Search Actions":
                    reply = input("What action are you looking for?\n")
                    if reply in ActionCatalog.keys():
                        print("Action found!\n /\\_/\\ \n( ^.^ )\n > ^ < ")
                        time.sleep(0.5)
                        for items in ActionCatalog[reply]:
                            print(items)
                            time.sleep(1)
                            print("I hope that was helpful")
                    else:
                        print("Could not find an action named " + reply)
                case "End Turn":
                    print("end of turn")
                    time.sleep(0.5)
                    break
                case "End Combat":
                    print("End of combat")
                    return()
                case "D20":
                    rolld20()
                case "D12":
                    rolld12()
                case "D10":
                    rolld10()
                case "D8":
                    rolld8()
                case "D6":
                    rolld6()
                case "D4":
                    rolld4()
                case "Saving Throw":
                    while True:
                        isc = False
                        c = input("Who do you want to roll a saving throw for(Enter the tag of the enemy if rolling a saving throw for an enemy)").strip().title()
                        if c in name.keys():
                             print("You can roll a saving throw for " + c)
                             isc = True
                             break
                        if c in incombat.keys():
                             print("You can roll a saving throw for " + c)
                             break
                    while True:
                        temp = input("What kind of saving throw do you want to roll").strip().title()
                        match temp:
                            case "Strength" | "Dexterity" | "Constituition" | "Intelligence" | "Wisdom" | "Charisma":
                                match temp:
                                    case "Strength":
                                        temp = "STR"
                                    case "Dexterity":
                                        temp = "DEX"
                                    case "Constituition":
                                        temp = "CON"
                                    case "Intelligence":
                                        temp = "INT"
                                    case "Wisdom":
                                        temp = "WIS"
                                    case "Charisma":
                                        temp = "CHA"
                                break
                            case "STR" | "DEX" | "CON" | "INT" | "WIS" | "CHA":
                                break
                            case _:
                                print("Enter a valid saving throw from list below")
                                print("Strength")
                                print("Dexterity")
                                print("Constituition")
                                print("Intelligence")
                                print("Wisdom")
                                print("Charisma")
                    while True:
                        t = input("Are there any additional modifiers you would like to add to this saving throw(Y/N)").strip().capitalize()
                        match t:
                            case "Y" | "Yes":
                                t = "Y"
                                break
                            case "N" | "No":
                                t = "N"
                                break
                            case _:
                                print("Enter either Y/N")
                    if t == "Y":
                        while True:
                            tempans = input("Is the modifier positive, negative?\n").strip().capitalize()
                            match tempans:
                                case "Positive" | "Negative" :
                                    break 
                                case _:
                                    print("enter a valid choice")        
                        while True:
                            modifier = input("What is the modifier(the number like if the modifier was +2 you would input 2)\n").strip()
                            try:
                                modifier = int(modifier)
                            except:
                                pass
                            try:
                                if modifier > 0:
                                    break
                            except:
                                print("Enter a whole non zero number")  
                        if tempans == "Positive":
                            modifier = int("+" + str(modifier))
                        if tempans == "Negative":
                            modifier = int("-" + str(modifier))
                    if temp == "STR":
                        if isc:
                            r = rolld20()
                            dr = r + character_stats[c][2] + modifier
                            print( "they rolled a " + str(dr))
                        else:
                            r = rolld20()
                            dr = r + enemy_catalog[c][3] + modifier
                            print( "they rolled a " + str(dr))
                    elif temp == "DEX":
                        if isc:
                            r = rolld20()
                            dr = r + character_stats[c][3] + modifier
                            print( "they rolled a " + str(dr))
                        else:
                            r = rolld20()
                            dr = r + enemy_catalog[c][4] + modifier
                            print( "they rolled a " + str(dr))
                    elif temp == "CON":
                        if isc:
                            r = rolld20()
                            dr = r + character_stats[c][4] + modifier
                            print( "they rolled a " + str(dr))
                        else:
                            r = rolld20()
                            dr = r + enemy_catalog[c][5] + modifier
                            print( "they rolled a " + str(dr))
                    elif temp == "INT":
                        if isc:
                            r = rolld20()
                            dr = r + character_stats[c][5] + modifier
                            print( "they rolled a " + str(dr))
                        else:
                            r = rolld20()
                            dr = r + enemy_catalog[c][6] + modifier
                            print( "they rolled a " + str(dr))
                    elif temp == "WIS":
                        if isc:
                            r = rolld20()
                            dr = r + character_stats[c][6] + modifier
                            print( "they rolled a " + str(dr))
                        else:
                            r = rolld20()
                            dr = r + enemy_catalog[c][7] + modifier
                            print( "they rolled a " + str(dr))
                    else:
                        if isc:
                            r = rolld20()
                            dr = r + character_stats[c][7] + modifier
                            print( "they rolled a " + str(dr))
                        else:
                            r = rolld20()
                            dr = r + enemy_catalog[c][8] + modifier
                            print( "they rolled a " + str(dr))
                case "Modify Enemy Health":
                    while True:
                        e = input("What enemy's health do you want to modify(input their tag)").strip().title()
                        if e == "Quit":
                            break
                        elif e in incombat:
                            break
                        else:
                            print("Type one of the enemy tags from below to modify their health or type quit to quit")
                            for x in incombat.keys():
                                print(x)
                    while True: 
                        ans = "" 
                        if e == "Quit":
                            break
                        ans = input("Do you want to add or remove health from an enemy").strip().capitalize()
                        if ans == "Add" or ans == "Remove":
                            break
                        else:
                            print("Choose either add or remove")
                            time.sleep(0.7)
                    if ans == "Add":
                        while True:
                            inp = input("How much health do you want to add")
                            try:
                                inp = int(inp)
                            except:
                                pass
                            try:
                                if inp > 0:
                                    break
                            except:
                                print("enter a non zero whole number")
                        incombat[e][0] += inp
                    elif ans == "Remove":
                        while True:    
                            print("How much health do you want to remove")
                            inp = input("they have " + str(incombat[e][0]))
                            try:
                                inp = int(inp)
                            except:
                                pass
                            try:
                                if inp > 0:
                                    break
                            except:
                                print("enter a non zero whole number")
                        incombat[e][0] -= inp
                        if incombat[e][0] < 1:
                            incombat.pop(e)
                            print(e + " died")
                    else:
                        pass
                case "Check Hit":
                    while True:
                        temp = input("who are you checking the AC for(Type in the tag for the enemy)")
                        isc = False
                        if temp in enemy_catalog.keys():
                            break
                        elif temp in name.keys():
                            isc = True
                            break
                        else:
                            print("Enter an actual player name or enemy tag")
                    while True:
                        inp = input("what is the roll + modifiers for the attack to hit")
                        try:
                            inp = int(inp)
                        except:
                            pass
                        try:
                            if inp > 0:
                                break
                        except:
                            print("enter a whole non zero number")
                    if isc:
                        if character_stats[temp][0] > inp:
                            print("That doesn't hit")
                        else: 
                            print("That hits")
                    else:
                        if incombat[temp][1] > inp:
                            print("That doesn't hit")
                        else: 
                            print("That hits use modify health to deal damage to this enemy")
                case _:
                    print("Enter an action that is listed in the help list. to see the list of actions that work type Help")
def remove():
    while True:
        prev = input("choose a player name to modify\n").strip().title()
        if prev in name.keys():
            ans = input("Are you sure you want to do this?(Y/N)\n").strip().capitalize()
            match ans:
                case "Y" | "Yes":
                    ans = input("Are you completly sure? This cannot be undone(Y/N)\n").strip().capitalize()
                    match ans:
                        case "Y" | "Yes":
                            name.pop(prev)
                            character_stats.pop(prev)
                            max_spell_slots.pop(prev)
                            print(prev + " was erased")
                            break
                        case "N" | "No":
                            return()
                case "N" | "No":
                    return()
        elif prev == "Quit":
            return()
        else:
            print("choose a valid player name, current player names are listed below or type Quit to Quit")
            time.sleep(0.5)
            for x in name.keys():
                print(x)
                time.sleep(0.5)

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
    reply = input("What do you want to do?(type help for a list of actions)?\n").strip().title()
    match reply:
        case "Name Change":
              while True:
                    prev = input("choose a player name to modify\n").strip().title()
                    if prev in name.keys():
                        new = input("⬇ Type new name below ⬇\n")
                        name[new] = name.pop(prev)
                        character_stats[new] = character_stats.pop(prev)
                        max_spell_slots[new] = max_spell_slots.pop(prev)
                        break
                    else:
                        print("choose a valid player name, current player names are listed below")
                        time.sleep(0.5)
                        for x in name.keys():
                            print(x)
                            time.sleep(0.5)
        case "AC":
            for x,y in character_stats.items():
                key = x
                ac = character_stats[key][1]
                print(x + "'s AC is",ac)
                time.sleep(0.5)
        case "Spell Slots":
            for x,y in spell_slots_left.items():
                print(x + " has " + y + " spell slots left!")
                time.sleep(0.5)
        case "Help":
            print("Type help for help")
            print("type name change to change a players name")
            print("Type AC for all character's ACs")
            print("type spell slots to see how many spell slots a player has left")
            print("Type add enemy to add a new enemy")
            print("Type combat to start combat")
            print("Type d20 to roll a d20")
            print("Type d12 to roll a d12")
            print("Type d10 to roll a d10")
            print("Type d8 to roll a d8")
            print("Type d6 to roll a d6")
            print("Type d4 to roll a d4")
            print("Type Add player to add a new player")
            print("Type remove player to remove an exisiting player")
        case "Add Enemy":
            enemys()
        case "Add Player":
            initCharacterName()
        case "Remove Player":
            remove()   
        case "D20":
            rolld20()
        case "D12":
            rolld12()
        case "D10":
            rolld10()
        case "D8":
            rolld8()
        case "D6":
            rolld6()
        case "D4":
            rolld4()
        case "Combat":
            combat()
        case "End":#put as second to last case
            print("Thanks to https://patorjk.com/software for the ascii text")
            print("Thanks to meli from voyage for help with what I should include")
            print("GOOD BYE")
            break
        case _:
            print("Enter applicable action. Type help for a list of applicable actions")
input("")
sys.exit()