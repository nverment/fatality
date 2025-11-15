import random
import os
os.system("python anakim.py")

class Character:
    name = ""
    race = None
    subr = None
    trait = None
    racism = None
    sex = None
    gender = None
    height = None
    weight = None

    most_attr = None
    least_attr = None

    facial_features = []

    # UNIMPLEMENTED
    strength = 0
    agility = 0
    intelligence = 0
    wisdom = 0
    charisma = 0

    def __init__(self, name):
        self.name = name

    def roll_d(num: int, times: int):
        if num not in [4, 6, 8, 10, 12, 20, 100]:
            print(f"d{num} does not exist!")
            return -1
        res = 0
        for i in range(times):
            res += random.randrange(1, num + 1)
        return res

    def get_anakim_trait(roll: int):
        anakim_traits = {
            range(1, 19): """The Anakim has absolute odds of reproduction. If M, he will impregnate any F with whom he copulates. If F, she will become pregnant by any M with whom she copulates.""",

            # TODO maybe change the drive
            range(19,20): """The Anakim has abnormal hatred for Fs. Whenever within 1d100 feet of one, the anakim must pass a Drive sub-ability check at TH17 or attack with intent to kill.""",

            range(20,22): """The Anakim has a body that casts no shadow.""",

            range(22, 30): """The Anakim is overconfident due to their demonic heritage, therefore suffers a penalty of 2d20 Common Sense.""",

            range(30, 61): """The Anakim has the legs and hooves of a goat, decreasing Bodily Attractiveness by 3d10.""",

            range(61, 63): """The Anakim causes alarm or fear in animals.""",

            range(63, 85): """The Anakim has demonic intellect. Gains +1d20 Intelligence sub-ability points.""",

            range(85, 101): """The Anakim is sensitive to others' motives. Therefore they have a 50% chance of success against Trickery. If they fail this check, they may still make their normal Trickery skill check."""
        }
        for roll_range, description in anakim_traits.items():
            if roll in roll_range:
                print(description)
                return description
        return "No trait found."

    def roll_race(charr :Character):
        roll = roll_d(100,1)
        print(f"\nRolling for race ...")

        # anakim
        if roll == 1:
            race = races[0]
            subr = races[0]
        # bugbear
        elif roll in range(2, 13):
            race = "Bugbear"
            subr = races[1]
        # dwarf
        elif roll in range(13, 20):
            race = "Dwarf"
            subr = races[2]
        elif roll == 20:
            race = "Dwarf"
            subr = races[3]
        elif roll == 21:
            race = "Dwarf"
            subr = races[4]
        # elf
        elif roll == 22:
            race = "Elf"
            race = races[5]
        elif roll == 23:
            race = "Elf"
            subr = races[6]
        # human
        elif roll in range(24, 40):
            race = "Human"
            subr = races[7]
        # troll
        elif roll in range(40, 44):
            race = "Troll"
            subr = races[14]
        elif roll in range(44, 49):
            race = "Troll"
            subr = races[15]
        # kobold
        elif roll in range(54, 74):
            race = "Kobold"
            subr = races[8]
        # ogre
        elif roll in range(74, 80):
            race = "Ogre"
            subr = races[9]
        elif roll in range(80, 82):
            race = "Ogre"
            subr = races[10]
        elif roll in range(82, 88):
            race = "Ogre"
            subr = races[11]
        elif roll in range(88, 91):
            race = "Ogre"
            subr = races[12]
        # troll again
        elif roll in range(91, 101):
            race = "Troll"
            subr = races[13]
        # edge case that i missed ??
        else:
            race = "Troll"
            subr = races[13]
            
        charr.race = race
        charr.subr = subr

    def roll_trait(charr :Character):
        roll = roll_d(100,1)
        print(f"Rolling for trait...")

        if charr.race=="Anakim":
            trait = get_anakim_trait(roll) 
        else:
            trait = "Your race has no special traits.\n"
        charr.trait = trait

    def roll_racism(charr :Character):
        print(f"Rolling for racism...")
        roll1 = roll_d(6,1)
        if roll1 >= 4:
            targ = []
            for i in range(random.randrange(1,10)):
                targg = random.choice(races)
                if not (targg == charr.race):
                    targ.append(targg)
        else:
            targ = []
        targ = set(targ)
        charr.racism = targ

    def roll_sex(charr :Character):
        if (random.randrange(1,10) >= 5):
            charr.sex = "M"
        else:
            charr.sex = "F"
        
        # chance for character to have different sex - gender
        if (roll_d(10,1) == 1):
            if charr.sex == "M": charr.gender = "F"
            else: charr.gender = "M"
        else:
            charr.gender = charr.sex

    def roll_height(charr :Character):
        race = charr.race.capitalize()
        sex = charr.sex

        if race not in height_data:
            raise ValueError(f"Unknown race: {race}")
        if sex not in height_data[race]:
            raise ValueError(f"Unknown gender for {race}: {charr.gender}")

        nums, sides, base = height_data[charr.race][charr.gender]
        roll = roll_d(sides, nums) 
        height = base + roll

        # approx height
        avg_height = base + (nums * sides) // 2

        # modifiers
        if height > avg_height + 2:
            strength_mod, agility_mod = +1, -1
        elif height < avg_height - 2:
            strength_mod, agility_mod = -1, +1
        else:
            strength_mod = agility_mod = 0

        charr.height = height
        charr.strength = strength_mod
        charr.agility = agility_mod

    def roll_weight(charr :Character):
        race = charr.race.capitalize()
        sex = charr.sex

        if race not in weight_data:
            raise ValueError(f"Unknown race: {charr.race}")
        if sex not in weight_data[race]:
            raise ValueError(f"Unknown gender for {charr.race}: {charr.gender}")

        nums, sides, base = weight_data[charr.race][charr.gender]
        roll = roll_d(sides, nums) 
        weight = base + roll

        # approx height
        avg_weight = base + (nums * sides) // 2

        # modifiers
        if weight > avg_weight + 2:
            strength_mod, agility_mod = +1, -1
        elif weight < avg_weight - 2:
            strength_mod, agility_mod = -1, +1
        else:
            strength_mod = agility_mod = 0

        charr.weight = weight
        charr.strength += strength_mod
        charr.agility += agility_mod

    def attr_features(charr: Character):
        feat = [None, None]

        for i in range(2):
            roll = roll_d(100, 1)

            if roll in range(1, 16):
                feat[i] = "Hair"
            elif roll in range(16, 26):
                feat[i] = "Eyes"
            elif roll in range(26, 31):
                feat[i] = "Lips"
            elif roll in range(31, 36):
                feat[i] = "Voice"
            elif roll in range(36, 51):
                feat[i] = "Face"
            elif roll in range(51, 56):
                feat[i] = "Crotch"
            elif roll in range(56, 66):
                feat[i] = "Chest"
            elif roll in range(66, 76):
                feat[i] = "Waist"
            elif roll in range(76, 86):
                feat[i] = "Buttocks"
            elif roll in range(86, 91):
                feat[i] = "Legs"
            elif roll in range(91, 96):
                feat[i] = "Hands/Feet"
            elif roll in range(96, 101):
                feat[i] = "Mannerisms"
            else:
                feat[i] = "Unknown"

        # store in character for later handling
        charr.most_attr = feat[0]
        charr.least_attr = feat[1]

    def facial_features(char :Character):
        debug = 0

        if debug:
            testarr = [2,2,2,4,5,2,11]
            for i in range(len(testarr)):
                roll = testarr[i]
                feat = facial_feature_table.get(str(roll))
                # print(f"[{i}] feat:\t{feat}")
                while not feat in char.facial_features:
                    char.facial_features.append(feat)
                    break
        else:
            facial_features = []
            for i in range(3):
                roll = roll_d(100,1)
                feat = facial_feature_table.get(str(roll))
                while not feat in char.facial_features:
                    char.facial_features.append(feat)
                    break

global races, height_data, facial_feature_table

facial_feature_table = {
    # Ears
    "0": "Ears, big / Dumb / -1d4 Facial Charisma",
    "1": "Ears, high or above eyebrow / High mental capacity / +1d4 Facial Charisma",
    "2": "Ears, low or below eye-level / Low mental capacity / -1d4 Facial Charisma",
    "3": "Eyebrows, blade / Brave, righteous, a magnet for attacks",
    "4": "Eyebrows, weighing down the eyes / Prone to manipulation, easily controlled",
    "5": "Eyebrows, dense with curled up tail / Changeable, does not know limits, brave",
    "6": "Eyebrows, distinct + prominent arch / Emotionally indecisive, gutsy, smart",
    "7": "Eyebrows, downward sloping / Opportunistic, selfish, debauched",
    "8": "Eyebrows, feather or upward sloping / Opportunistic, shifty, ill-intentioned",
    "9": "Eyebrows, hemispherical / Overly emotional, extravagant, kind-hearted",
    "10": "Eyebrows, short and blunt / Opportunistic, impatient, heartless / -1d4 Facial Charisma",
    "11": "Eyebrows, they run together / Dumb and animalistic / -1d4 Facial Charisma",
    
    # Eyelashes
    "12": "Eyelashes, long / Proud, vainglorious, audacious / +1d4 Facial Charisma",
    
    # Eyes
    "13": "Eye, lazy / Stupid and annoying / -1d10 Facial Charisma",
    "14": "Eyes, deep set with well-defined irises / Diplomatic, understanding, and orderly",
    "15": "Eyes, downward sloping / Irresponsible, philanderers",
    "16": "Eyes, hooded and downsloping lid / Harshly realistic, not one to return favors",
    "18": "Eyes, large (frog-eyes) / Unstable, luxurious / -1d4 Facial Charisma",
    "19": "Eyes, recessed or deep / Crafty",
    "20": "Eyes, small / Lacks discipline, needs to win, active, good observer / -1d4 Facial Charisma",
    "21": "Eyes, small irises surrounded by white / Ruthless, crafty, cold, highly strung, a plotter / -1d4 Facial Charisma",
    "22": "Eyes, surrounded by bags and rings / Target for bullying, weak character / -1d4 Facial Charisma",
    "23": "Eyes, tired / Sloppy, illogical, dominated / -1d4 Facial Charisma",
    
    # Forehead
    "30": "Forehead, large / Irascible, cruel / -1d4 Facial Charisma",
    
    # Hair
    "31": "Hair, facial, excessive / Brutal and overbearing / -1d4 Facial Charisma if female",
    
    # Jawbone
    "32": "Jawbone, accentuated / Masculinity / +1d4 Facial Charisma if male, -1d4 if female",
    "33": "Jawbone, diminished / Femininity / -1d4 Facial Charisma if male, +1d4 if female",
    
    # Moles
    "34": "Mole, above mouth / Financially stable",
    "35": "Mole, brow / Big heart, tolerant, pleasant",
    "36": "Mole, cheekbones / Likely to end up victims of love triangles",
    "37": "Mole, ear / Noble, one who repays favors, good friend",
    "38": "Mole, lip / Intestinal problems",
    "40": "Mole, nasal / Prone to financial losses, chronic medication reliance",
    "41": "Mole, off the side of eye / Prone to love triangles",
    "42": "Mole, sole of foot / Potential leadership",
    "44": "Mole, throat / Prone to intestinal problems",
    
    # Mouth
    "45": "Mouth, big lips / Daring, reckless, lewd, and untruthful / -1d4 Facial Charisma",
    "46": "Mouth, crooked, uneven lips / Hard to please, tantrum-thrower, irrational / -1d4 Facial Charisma",
    "47": "Mouth, downward sloping / Unreasonable, blamers, scorekeepers",
    
    # Mouth, facial features rolls 48–100
    "48": "Mouth, full lips / Dumb / -1d4 Facial Charisma",
    "49": "Mouth, protruding upper lip / High mental capacity / +1d4 Facial Charisma",
    "50": "Mouth, protruding lower lip / Low mental capacity / -1d4 Facial Charisma",
    "51": "Mouth, rectangular lips / Brave, righteous, a magnet for attacks",
    "52": "Mouth, thin upper lip / Prone to manipulation, easily controlled",
    "53": "Mouth, upward sloping / Changeable, does not know limits, brave",
    "54": "Nose, big / Emotionally indecisive, gutsy, smart",
    "55": "Nose, big nostrils / Opportunistic, selfish, debauched",
    "56": "Nose, bony / Opportunistic, shifty, ill-intentioned",
    "57": "Nose, broad / Overly emotional, extravagant, kind-hearted",
    "58": "Nose, bulbous end / Opportunistic, impatient, heartless / -1d4 Facial Charisma",
    "59": "Nose, large and rounded / Dumb and animalistic / -1d4 Facial Charisma",
    "60": "Nose, slender and hooked / Proud, vainglorious, audacious / +1d4 Facial Charisma",
    "61": "Nose, small nostrils / Stupid and annoying / -1d10 Facial Charisma",
    "62": "Nose, sharp-tipped / Diplomatic, understanding, and orderly",
    "63": "Teeth, yellowed or unkempt / Irresponsible, philanderers",
    "64": "Teeth, healthy / Harshly realistic, not one to return favors",
    "65": "Teeth, missing / Unstable, luxurious / -1d4 Facial Charisma",
    "66": "Teeth, crooked / Crafty",
    "67": "Teeth, prominent / Lacks discipline, needs to win, active, good observer / -1d4 Facial Charisma",
    "68": "Teeth, gapped / Ruthless, crafty, cold, highly strung, a plotter / -1d4 Facial Charisma",
    "69": "Teeth, shiny / Target for bullying, weak character / -1d4 Facial Charisma",
    "70": "Mouth, facial full lips / Healthy, good family fortune, and charismatic +1d4 Facial Charisma",
    "71": "Mouth, protruding upper lip / Egotistic, shows greater concern for self / -1d4 Facial Charisma",
    "72": "Mouth, protruding lower lip / Altruistic, shows greater concern for others / -1d4 Facial Charisma",
    "73": "Mouth, rectangular lips / Wealthy, of upper class stock, aristocratic",
    "74": "Mouth, thin upper lip / Selfish, inconsiderate of others’ feelings / -1d4 Facial Charisma",
    "75": "Mouth, upward sloping / Strong-willed, tendency to rise in society",
    "76": "Nose, big / Weak and curious / -1d4 Facial Charisma",
    "77": "Nose, big nostrils / Waster of money, generous",
    "78": "Nose, bony / Low intelligence, good health",
    "79": "Nose, broad / Attracts trouble, covetous, brave, gutsy / -1d4 Facial Charisma",
    "80": "Nose, bulbous end / Insensitive, swinish / -1d4 Facial Charisma",
    "81": "Nose, large and rounded / Magnanimous / -1d4 Facial Charisma",
    "82": "Nose, slender and hooked / Eagle-like / -1d4 Facial Charisma",
    "83": "Nose, small nostrils / Stingy scorekeepers, good savers",
    "84": "Teeth, yellowed or unkempt / Irascible, easily provoked / -1d4 Facial Charisma",
    "85": "Teeth, healthy / Cruel / -1d4 Facial Charisma",
    "86": "Teeth, missing / Dumb / -1d4 Facial Charisma",
    "87": "Teeth, crooked / High mental capacity / +1d4 Facial Charisma",
    "88": "Teeth, prominent / Low mental capacity / -1d4 Facial Charisma",
    "89": "Teeth, gapped / Brave, righteous",
    "90": "Teeth, shiny / Prone to manipulation, easily controlled",
    "91": "Teeth, straight / Changeable, does not know limits, brave",
    "92": "Teeth, sharp / Emotionally indecisive, gutsy, smart",
    "93": "Teeth, large / Opportunistic, selfish, debauched",
    "94": "Teeth, small / Opportunistic, shifty, ill-intentioned",
    "95": "Teeth, uneven / Overly emotional, extravagant, kind-hearted",
    "96": "Teeth, strong / Opportunistic, impatient, heartless / -1d4 Facial Charisma",
    "97": "Teeth, weak / Dumb and animalistic / -1d4 Facial Charisma",
    "98": "Teeth, crooked / Proud, vainglorious, audacious / +1d4 Facial Charisma if male",
    "99": "Teeth, yellow / Stupid and annoying / -1d10 Facial Charisma",
    "100": "Teeth, missing / Diplomatic, understanding, and orderly"
}


races = [
        "Anakim", "Bugbear", "Black Dwarf", "Brown Dwarf", "White Dwarf", 
        "Dark Elf", "White Elf", "Human", "Kobold", "Ogre", "Cliff Ogre", 
        "Gruagach Ogre", "Kinder-fesser Ogre", "Borbytingarna Troll", 
        "Hill Troll", "Subterranean Troll"
    ]

height_data = {
    "Anakim": {"M": (2, 20, 193.0), "F": (4, 10, 172.7)},
    "Bugbear": {"M": (8, 8, 144.8), "F": (8, 10, 127.0)},
    "Dwarf": {"M": (6, 6, 68.6), "F": (8, 4, 78.7)},
    "Elf": {"M": (6, 4, 83.8), "F": (6, 4, 83.8)},
    "Human": {"M": (6, 6, 124.5), "F": (8, 4, 111.8)},
    "Kobold": {"M": (6, 6, 83.8), "F": (6, 4, 91.4)},
    "Ogre": {"M": (6, 8, 205.7), "F": (8, 6, 172.7)},
    "Troll": {"M": (6, 8, 175.3), "F": (8, 6, 172.7)},
}

weight_data = {
    "Anakim": {"M": (3, 100, 113.0), "F": (2, 100, 45.0)},
    "Bugbear": {"M": (2, 100, 90.7), "F": (1, 100, 90.7)},
    "Dwarf": {"M": (4, 10, 35.4), "F": (6, 6, 40.8)},
    "Elf": {"M": (2, 6, 24.0), "F": (2, 4, 22.7)},
    "Human": {"M": (6, 20, 68.0), "F": (6, 12, 52.0)},
    "Kobold": {"M": (3, 6, 36.0), "F": (2, 6, 32.0)},
    "Ogre": {"M": (3, 100, 226.8), "F": (2, 100, 181.4)},
    "Troll": {"M": (6, 20, 113.4), "F": (6, 12, 113.4)},
}


# region test

def test_facial():
    facial_features(char1)
    print(f"Character facial features:")
    for i in range(3):
        print(f"\t- {char1.facial_features[i]}")

def make_char(funct :str):
    print(f"Supposedly the name goes here, but we will put it at the end\n")
    char1 = Character("Joe") 
    if funct == "race":
        roll_race(char1)
        print(f"\tReturned race: {char1.race} [{char1.subr}]\n")
    elif funct == "facial":
        func = f"test_{funct}"
        print(func)
        getattr(self, funct)()
    else:
        print(f"Supposedly the name goes here, but we will put it at the end\n")
        char1 = Character("Joe") 

        roll_race(char1)
        print(f"\tReturned race: {char1.race} [{char1.subr}]\n")

        trait = roll_trait(char1)
        print(f"\t{char1.trait}")

        roll_racism(char1)
        if len(char1.racism):
            print(f"\tYour character is racist against: {char1.racism}")
        else:
            print(f"\tYour character is not racist.")

        print(f"\nRolling for sex - gender...")
        roll_sex(char1)
        print(f"\tCharacter sex: {char1.sex}")
        if not (char1.sex == char1.gender) :
            print(f"\tCharacter gender: {char1.gender}")
            
        print(f"\nRolling for height...")
        roll_height(char1)
        print(f"\t{char1.race} ({char1.sex}): {char1.height} tall")
        print(f"\tModifiers: Strength {char1.strength}, Agility {char1.agility}")

        print(f"\nRolling for weight...")
        roll_weight(char1)
        print(f"\t{char1.race} ({char1.sex}): {char1.weight} kg")
        print(f"\tModifiers: Strength {char1.strength}, Agility {char1.agility}")

        print("\nYou don't have to roll for the following features (mostly because I don't feel like implementing them, but also I genunely don't see the fucking point.)\n")

        # hair_color = input("Hair color: ")
        # skin_color = input("Skin color: ")
        # char1.hair_color = hair_color
        # char2.skin_color = skin_color

        attr_features(char1)
        print(f"\n{char1.name}'s: \n\tmost attractive feature is: {char1.most_attr}\n\tleast attractive feature is: {char1.least_attr}")

        facial_features(char1)
        print(f"Character facial features:")
        for i in range(3):
            print(f"\t- {char1.facial_features[i]}")



make_char("facial")