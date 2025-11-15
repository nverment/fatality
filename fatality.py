import tkinter as tk
from tkinter import scrolledtext
import random
import os
os.system("python anakim.py")


# region Globals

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

temperament_strengths_table = {
    "Sanguine": [
        "Appealing personality", "Talkative", "Good sense of humor", "Enthusiastic",
        "Cheerful", "Curious", "Sincere", "Turns disaster into humor",
        "Volunteers for jobs", "Creative and colorful", "Easily inspires others",
        "Easily makes friends", "Loves characters", "Thrives on compliments",
        "Envied by others", "Does not hold grudges", "Apologizes quickly",
        "Spontaneous", "Stimulates activity", "Thrives on opposition",
        "Has little need for friends", "Will work for group activity",
        "Will lead and organize", "Is usually right", "Excels in emergencies"
    ],
    "Choleric": [
        "Born leader", "Dynamic and active", "Compulsive need to change",
        "Must correct wrongs", "Strong-willed", "Decisive", "Unemotional",
        "Not easily discouraged", "Independent", "Self-sufficient", "Confident",
        "Can run anything", "Goal-oriented", "Sees the whole picture",
        "Organizes well", "Seeks practical solutions", "Moves quickly to action",
        "Delegates work", "Insists on production", "Stimulates activity",
        "Thrives on opposition", "Will lead and organize"
    ],
    "Melancholic": [
        "Thoughtful", "Analytical", "Serious and purposeful", "Prone to genius",
        "Talented and creative", "Artistic or musical", "Philosophical/Poetic",
        "Appreciates beauty", "Sensitive to others", "Self-sacrificing",
        "Conscientious", "Idealistic", "Perfectionist", "Schedule-oriented",
        "Conscious of details", "Persistent", "Orderly and organized", "Neat and tidy",
        "Economical", "Sees the problems", "Finds creative solutions",
        "Cautiously makes friends", "Avoids causing attention", "Faithful and devoted",
        "Compassionate", "Seeks ideal mate"
    ],
    "Phlegmatic": [
        "Low-key", "Easy-going", "Relaxed", "Cool, calm, and collected", "Patient",
        "Quiet, but witty", "Sympathetic", "Keeps emotions hidden",
        "All-purpose character", "Good parent", "Is not in a hurry",
        "Can take good with bad", "Does not get upset", "Competent and steady",
        "Peaceful and agreeable", "Administrative ability", "Mediates problems",
        "Avoids conflicts", "Good under pressure", "Finds the easy way",
        "Good listener", "Has many friends", "Inoffensive", "Dry sense of humor",
        "Has compassion & concern"
    ]
}

temperament_weaknesses_table = {
    "Sanguine": [
        "Compulsive talker", "Exaggerates", "Elaborates", "Dwells on trivia",
        "Cannot remember names", "Scares others away", "Too happy for some",
        "Has restless energy", "Egotistical", "Complains", "Naïve",
        "Has loud voice and laugh", "Controlled by circumstances", "Angers easily",
        "Seems phony to some", "Never matures", "Forgets obligations",
        "Does not follow-through", "Loses confidence", "Undisciplined",
        "Priorities out of order", "Decides by feelings", "Distracted easily",
        "Hates to be alone", "Needs to be center stage", "Wants to be popular",
        "Looks for credit", "Dominates conversations", "Interrupts",
        "Does not listen", "Fickle and forgetful", "Makes excuses",
        "Repeats stories"
    ],
    "Choleric": [
        "Bossy", "Impatient", "Quick-tempered", "Cannot relax", "Too impetuous",
        "Enjoys controversy", "Argumentative", "Will not give up if losing",
        "Comes on too strong", "Inflexible", "Is not complimentary",
        "Dislikes tears/emotions", "Little tolerance for mistakes",
        "Unsympathetic", "Does not analyze details", "Bored by trivia",
        "May be rude", "May make rash decisions", "Manipulates others",
        "Demanding of others", "Workaholic", "Demand loyalty", "Tends to use characters",
        "Dominates others", "Can do everything better", "Knows everything",
        "Too independent", "Decides for others", "Possessive", "Cannot say 'I’m Sorry'",
        "May be right, but unpopular"
    ],
    "Melancholic": [
        "Moody/Depressed", "Enjoys being hurt", "False humility", "Off in another world",
        "Remembers negatives", "Low self-image", "Selective hearing",
        "Self-centered", "Too introspective", "Guilty feelings", "Persecution complex",
        "Tends to hypochondria", "Not character-oriented", "Bothered by imperfection",
        "Chooses difficult work", "Hesitant to start projects", "Plans too much",
        "Prefers analysis to work", "Hard to please", "Standards too high",
        "Deep need for approval", "Lives through others", "Insecure socially",
        "Withdrawn/remote", "Critical of others", "Withholds affection",
        "Dislikes those in opposition", "Suspicious of characters", "Antagonistic",
        "Vengeful", "Unforgiving", "Full of contradictions", "Skeptical of compliments"
    ],
    "Phlegmatic": [
        "Unenthusiastic", "Fearful", "Worried", "Indecisive", "Avoids responsibilities",
        "Quiet will of iron", "Selfish", "Too shy", "Too compromising", "Self-righteous",
        "Not goal-oriented", "Lacks self-motivation", "Hard to get moving",
        "Resents being pushed", "Lazy and careless", "Discourages others",
        "Would rather watch", "Dampens enthusiasm", "Stays uninvolved",
        "Indifferent to plans", "Judges others", "Sarcastic and teasing",
        "Resists change", "Hard to get moving", "Indifferent to plans",
        "Resents being pushed", "Skeptical of compliments"
    ]
}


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

freak_feature_table = [
    "Funnel Chest (Pectus Excavatum) / -1d10% Strength, -1d10 Bodily Attractiveness",
    "Hermaphrodite / No Gender Modifiers, -1d10 Bodily Attractiveness",
    "Pigeon Chest (Pectus Carinatum) / -1d10% Strength",
    "Polydactyly / +1d10 Hand-Eye Coordination for finger only",
    "Supernumerary Nipple / -1d10 Bodily Attractiveness"
]

temperament_table = {
    "Sanguine": "Leadership, Lively, Easygoing, Responsive, Talkative, Outgoing, Sociable",
    "Phlegmatic": "Clam, Even-tempered, Reliable, Controlled, Peaceful, Thoughtful, Careful, Passive",
    "Choleric": "Active, Optimistic, impulsive, Changeable, Excitable, Aggresive, Touchy",
    "Melancholic" : "Quiet, Unsociable, Reserved, Pessimistic, Sober, Rigid, Anxious, Moody"
}

mental_illness_table = [
    (1, 1, "Abasiophilia"),
    (2, 2, "Acrotomophilia"),
    (3, 11, "Anorexia Nervosa"),
    (12, 50, "Antisocial Personality Disorder"),
    (51, 51, "Autoabasiphilia"),
    (52, 91, "Avoidant Personality Disorder"),
    (92, 100, "Bipolar Disorder"),
    (101, 120, "Borderline Personality Disorder"),
    (121, 122, "Callomania"),
    (123, 123, "Choreomania"),
    (124, 128, "Coprophilia"),
    (129, 133, "Dementia"),
    (134, 140, "Dependent Personality Disorder"),
    (141, 145, "Depersonalization Disorder"),
    (146, 250, "Depression"),
    (251, 255, "Dissociative Fugue"),
    (256, 260, "Dissociative Identity Disorder"),
    (261, 265, "Eleuthomania"),
    (266, 270, "Egomania"),
    (271, 275, "Erotomania"),
    (276, 280, "Erotophonophilia"),
    (281, 285, "Esthesiomania"),
    (286, 300, "Exhibitionism"),
    (301, 305, "Formicophilia"),
    (306, 310, "Frotteurism"),
    (311, 330, "Generalized Anxiety Disorder"),
    (331, 335, "Histrionic Personality Disorder"),
    (336, 340, "Hypersomnia"),
    (341, 345, "Hypoxyphilia"),
    (346, 350, "Intermittent Explosive Disorder"),
    (351, 370, "Kleptomania"),
    (371, 390, "Mania"),
    (391, 395, "Megalomania"),
    (396, 400, "Narcissistic Personality Disorder"),
    (401, 405, "Narratophilia"),
    (406, 410, "Necrophilia"),
    (411, 420, "Noctomania"),
    (421, 450, "Nymphomania (female only)"),
    (451, 460, "Obsessive-Compulsive Disorder"),
    (461, 470, "Obsessive-Compulsive Personality"),
    (471, 475, "Oniomania"),
    (476, 480, "Onomatomania"),
    (481, 500, "Panic Disorder"),
    (501, 550, "Paranoia"),
    (551, 570, "Paranoid Personality Disorder"),
    (571, 590, "Pathological Gambling"),
    (591, 600, "Pedophilia"),
    (601, 700, "Phobia"),
    (701, 710, "Post-Traumatic Stress Disorder"),
    (711, 730, "Psychosis"),
    (731, 760, "Pyromania"),
    (761, 800, "Raptophilia"),
    (801, 849, "Satyromania (male only)"),
    (850, 864, "Schizoid Personality Disorder"),
    (865, 894, "Schizophrenia"),
    (895, 899, "Scoptophilia"),
    (900, 924, "Sexual Masochism"),
    (925, 949, "Sexual Sadism"),
    (950, 971, "Sleepwalking Disorder"),
    (972, 973, "Somnophilia"),
    (974, 975, "Trichotillomania"),
    (976, 977, "Urophilia"),
    (978, 978, "Vaginismus (female only)"),
    (979, 979, "Vomerophilia"),
    (980, 989, "Voyeurism"),
    (990, 998, "Zoophilia"),
    (999, 999, "Reroll once"),
    (1000, 1000, "Reroll twice"),
]

freak_info = [
    "Funnel Chest: The character has a large depression in their chest, which is caused by excessive rib growth that forces the sternum back.", 
    "Hermaphrodite: The character has both male and female genitalia.",
    "Pigeon Chest: The character has a chest that is bowed due to excessive rib growth that forces the sternum forward",
    "Polydactyly: Roll 1d100. The character has either an extra finger (01-50) or toe (51-100). Roll 1d100 to determine whether the left (01-50) or right (51-100) appendage. This extra digit is smaller than the normal digits. Consult the Aedile to determine where it grows from exactly. Hand-Eye Coordination is only enhanced if it is an extra finger.",
    "Supernumerary Nipple: The character has an extra nipple that does not function. This nipple is smaller than the normal nipples."
]

nipple_size = ["Very Small", "Small", "Medium", "Large", "Very Large"]

nipple_hue = ["Difficult to identify", "Light", "Meduim", "Dark"]

breast_size = ["AA", "A", "B", "C", "D", "<D"]

sexual_circ = ["Two fingers", "Three fingers", "Normal manhood", "Thick manhood", "Woman's fist", "Man's fist"]

manhood_size = ["Slim and short", "Medium and short", "Thick and short", "Slim and medium", "Medium and medium", "Thick and medium", "Slim and long", "Medium and long", "Thick and long"]

intoxication_table = ["Lack of self-control", "Extreme terror", "Drowsiness", "Dizziness", "Weakness", "Tremors", "Nausea", "Acute paranoia", "Stop"]

diseases = [
    "Anthrax",
    "Bubonic Plague",
    "Cancer",
    "Chicken Pox",
    "Common Cold",
    "Diabetes Insipidus",
    "Encephalitis",
    "Epilepsy",
    "Gangrene",
    "Influenza",
    "Leprosy",
    "Measles",
    "Mumps",
    "Muscular Dystrophy",
    "Rabies",
    "Smallpox",
    "Tourette’s Syndrome",
    "Tuberculosis",
    "Typhoid Fever",
    "Undulant Fever"
]

intelligence_table = [
    "Retard",
    "Slow",
    "Average",
    "Gifted",
    "Genius"
]

# roll = the result of the roll, sides = dsides, tablesize = items in table
def convert_to(roll :int, sides :int,tablesize:int):
    return roll*tablesize//sides

def roll_d(num: int, times: int):
        if num not in [4, 6, 8, 10, 12, 20, 100, 1000]:
            print(f"d{num} does not exist!")
            return -1
        return sum(random.randrange(1, num + 1) for _ in range(times))

# region Class

class Character:
    def __init__(self, name):
        self.name = name
        self.race = None
        self.subr = None
        self.trait = None
        self.racism = None
        self.sex = None
        self.gender = None
        self.height = None
        self.weight = None
        self.most_attr = None
        self.least_attr = None
        self.facial_features = []
        self.freak = None
        self.temperament = None
        self.temperament_stats = [None, None]
        self.birth = None
        self.social_class = None
        self.starting_funds = []
        self.education = None

        self.sexual = []

        self.intoxication = []

        self.disposition = [None, None]

        # Unimplemented base stats
        self.strength = 0
        self.agility = 0
        self.intelligence = 0
        self.wisdom = 0
        self.charisma = 0

    @staticmethod
    def get_anakim_trait(roll: int):
        anakim_traits = {
            range(1, 19): """The Anakim has absolute odds of reproduction. If M, he will impregnate any F with whom he copulates. If F, she will become pregnant by any M with whom she copulates.""",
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

    def roll_race(self):
        roll = roll_d(100, 1)
        print(f"\nRolling for race ...")

        if roll == 1:
            self.race = "Anakim"
            self.subr = races[0]
        elif roll in range(2, 13):
            self.race = "Bugbear"
            self.subr = races[1]
        elif roll in range(13, 20):
            self.race = "Dwarf"
            self.subr = races[2]
        elif roll == 20:
            self.race = "Dwarf"
            self.subr = races[3]
        elif roll == 21:
            self.race = "Dwarf"
            self.subr = races[4]
        elif roll == 22:
            self.race = "Elf"
            self.subr = races[5]
        elif roll == 23:
            self.race = "Elf"
            self.subr = races[6]
        elif roll in range(24, 40):
            self.race = "Human"
            self.subr = races[7]
        elif roll in range(40, 44):
            self.race = "Troll"
            self.subr = races[14]
        elif roll in range(44, 49):
            self.race = "Troll"
            self.subr = races[15]
        elif roll in range(54, 74):
            self.race = "Kobold"
            self.subr = races[8]
        elif roll in range(74, 80):
            self.race = "Ogre"
            self.subr = races[9]
        elif roll in range(80, 82):
            self.race = "Ogre"
            self.subr = races[10]
        elif roll in range(82, 88):
            self.race = "Ogre"
            self.subr = races[11]
        elif roll in range(88, 91):
            self.race = "Ogre"
            self.subr = races[12]
        elif roll in range(91, 101):
            self.race = "Troll"
            self.subr = races[13]
        else:
            self.race = "Troll"
            self.subr = races[13]
            
        print(f"\tReturned race: {self.race} [{self.subr}]\n")

    def roll_race_trait(self):
        roll = roll_d(100, 1)
        print(f"Rolling for trait...")
        if self.race == "Anakim":
            self.trait = self.get_anakim_trait(roll)
        else:
            self.trait = "Your race has no special traits.\n"
        print(f"\t{self.trait}")

    def roll_racism(self):
        print(f"Rolling for racism...")
        roll1 = roll_d(6, 1)
        if roll1 >= 4:
            targ = []
            for _ in range(random.randrange(1, 10)):
                targg = random.choice(races)
                if targg != self.race:
                    targ.append(targg)
        else:
            targ = ["Your character is not racist."]
        self.racism = set(targ)

    def roll_sex(self):
        self.sex = "M" if random.randrange(1, 10) >= 5 else "F"
        if roll_d(10, 1) == 1:
            self.gender = "F" if self.sex == "M" else "M"
        else:
            self.gender = self.sex
        print(f"\tCharacter sex: {self.sex}")
        if self.gender != self.sex:
            print(f"\tCharacter gender: {self.gender}")

    def roll_height(self):
        race = self.race
        sex = self.sex
        if race not in height_data or sex not in height_data[race]:
            raise ValueError(f"Unknown race or sex: {race}, {sex}")
        nums, sides, base = height_data[race][sex]
        roll = roll_d(sides, nums)
        height = base + roll
        avg_height = base + (nums * sides) // 2
        if height > avg_height + 2:
            self.strength += 1
            self.agility -= 1
        elif height < avg_height - 2:
            self.strength -= 1
            self.agility += 1
        self.height = height
        print(f"\t{self.race} ({self.sex}): {self.height} tall")
        print(f"\tModifiers: Strength {self.strength}, Agility {self.agility}")

    def roll_weight(self):
        race = self.race
        sex = self.sex
        if race not in weight_data or sex not in weight_data[race]:
            raise ValueError(f"Unknown race or sex: {race}, {sex}")
        nums, sides, base = weight_data[race][sex]
        roll = roll_d(sides, nums)
        weight = base + roll
        avg_weight = base + (nums * sides) // 2
        if weight > avg_weight + 2:
            self.strength += 1
            self.agility -= 1
        elif weight < avg_weight - 2:
            self.strength -= 1
            self.agility += 1
        self.weight = weight
        print(f"\t{self.race} ({self.sex}): {self.weight} kg")
        print(f"\tModifiers: Strength {self.strength}, Agility {self.agility}")

    def attr_features(self):
        feat = []
        for _ in range(2):
            roll = roll_d(100, 1)
            if roll < 16:
                feat.append("Hair")
            elif roll < 26:
                feat.append("Eyes")
            elif roll < 31:
                feat.append("Lips")
            elif roll < 36:
                feat.append("Voice")
            elif roll < 51:
                feat.append("Face")
            elif roll < 56:
                feat.append("Crotch")
            elif roll < 66:
                feat.append("Chest")
            elif roll < 76:
                feat.append("Waist")
            elif roll < 86:
                feat.append("Buttocks")
            elif roll < 91:
                feat.append("Legs")
            elif roll < 96:
                feat.append("Hands/Feet")
            else:
                feat.append("Mannerisms")
        self.most_attr, self.least_attr = feat
        print(f"\n{self.name}'s: \n\tmost attractive feature is: {self.most_attr}\n\tleast attractive feature is: {self.least_attr}")

    def roll_facial_features(self):
        print(f"\n{self.name} 's facial features:")
        for _ in range(3):
            roll = roll_d(100, 1)
            feat = facial_feature_table.get(str(roll))
            if feat and feat not in self.facial_features:
                self.facial_features.append(feat)
        for feat in self.facial_features:
            print(f"\t- {feat}")

    def roll_freak(self):
        print("\nRolling for freak of nature..")
        roll = roll_d(10,6)
        if roll == 1:
            roll2 = roll_d(100,1)
            rr = roll2//20
            self.freak = freak_feature_table[rr]
        else:
            self.freak = "You are not a freak."

    def roll_sexual(self):
        self.sexual.append(f"Nipple size:\t{random.choice(nipple_size)}")
        self.sexual.append(f"Nipple hue:\t{random.choice(nipple_hue)} nipples")
        self.sexual.append(f"Anal circ.:\t{random.choice(sexual_circ)}")
        if self.sex == "F":
            self.sexual.append(f"Breast size:\t{random.choice(breast_size)}")
            self.sexual.append(f"Vaginal circ.:\t{random.choice(sexual_circ)}")
        else:
            self.sexual.append(f"Manhood size:\t{random.choice(manhood_size)}")
            
        print("\nRolling for sexual traits...")
        for i in self.sexual:
            print(f"\t- {i}")

    def roll_intoxication(self):
        print("Rolling for intoxication...")
        print("Rolling for bad trip...")
        rr = roll_d(20,1)
        print(f"\tRolled {rr}")
        if rr >= 6:
            print("\tNo bad trip.")
        else:
            intox = random.choice(intoxication_table)
            self.intoxication.append(intox)
            while not intox == "Stop":
                intox = random.choice(intoxication_table)
                self.intoxication.append(intox)

    def roll_disease(self):
        dis = random.choice(diseases)
        print(f"{self.name} has been infected with {dis}.")
            
    def roll_all_skills(self):             
        print(f"Rolling for skills...:")
        roll_s_strength()
        roll_s_agility()
        roll_s_intelligence()
        roll_s_wisdom()
        roll_s_charisma()

    def roll_s_strength(self):
        print(f"Rolling for strength...")
        self.strength = roll_d(20,1)
        print(f"\tStrength: {self.strength}")

    def roll_s_agility(self):
        print(f"Rolling for agility...")
        self.agility = roll_d(20,1)      
        print(f"\tAgility: {self.agility}")
            
    def roll_s_intelligence(self):
        print(f"Rolling for intelligence...")
        self.intelligence = roll_d(20,1) 
        print(f"\tIntelligence: {self.intelligence}")

        # 1-4 retard 5-8 slow 9-12 avg 13-16 gifted 17-20 genius
        print(f"\t{intelligence_table[convert_to(self.intelligence-1, 20, 5)]}")
        if self.intelligence <=4:
            print(f"You have retard strength! Your strength increases by 2d10%.")
            print(f"New strength: {roll_d(10,2)*self.strength//100+self.strength}")

    def roll_s_wisdom(self):
        print(f"Rolling for wisdom...")
        self.wisdom = roll_d(20,1) 
        print(f"\tWisdom: {self.wisdom}")

    def roll_s_charisma(self):
        print(f"Rolling for charisma...")
        self.charisma = roll_d(20,1)   
        print(f"\tCharisma: {self.charisma}")

    def roll_disposition(self):
        morality = ["Moral", "Neutral", "Immoral"]
        ethicality = ["Ethical", "Neutral", "Unethical"]

        self.disposition[0] = random.choice(morality)
        self.disposition[1] = random.choice(ethicality)
        print(f"\nCharacter disposition: {self.disposition[0]} {self.disposition[1]}")

    def roll_religion(self):
        print(f"Rolling for religious disposition..")
        religion_table = [
            "Believes that god does not exist",
            "Believes in their god, but does not care",
            "Has worshipped before",
            "Worships regularly",
            "Worships fluently",
            "Worships frantically, willing to die for god"
        ]
        print(f"\t{religion_table[convert_to(roll_d(100,1), 100, 6)]}")

    def roll_temperament(self):
        stable = roll_d(100,1)
        extroverted = roll_d(100,1)
        if (stable>50 and extroverted>50):
            self.temperament = "Sanguine"
        elif (stable>50 and extroverted<50):
            self.temperament = "Phlegmatic"
        elif (stable<50 and extroverted>50):
            self.temperament = "Choleric"
        else:
            self.temperament = "Melancholic"
        print(f"Rolling for character temperament...\n\t{self.temperament}\n\t- {stable}% stable\n\t- {extroverted}% extroverted")
        self.temperament_stats = [stable, extroverted]

    def display_temperament(self):
        temp = self.temperament
        print(f"{temp} temperament strengths:")
        for i in range(len(temperament_strengths_table[temp])):
            print(f"\t{temperament_strengths_table[temp][i]}")
        print(f"{temp} temperament weaknesses:")
        for i in range(len(temperament_weaknesses_table[temp])):
            print(f"\t{temperament_weaknesses_table[temp][i]}")

    def roll_mental_illness(self):
        roll = roll_d(1000,1)
        print(f"Rolling for mental illness...")
        for low, high, result in mental_illness_table:
            if low <= roll <= high:
                print(f"\tResult: {result}.")

    def roll_birth_status(self):
        if roll_d(100,1) <20:
            self.birth = "Illegitimate"
            print(f"---- placeholder: this has a social class modifier -2")
        else:
            self.birth = "Legitimate"

    def roll_social_class_reg(roll, self):
        if roll <=97:
            self.social_class = "Serf"
            if roll<11:
                self.funds.append("Clothes on back")
            else:
                print(round(roll/10))
                self.funds.append(roll_d(100, round(roll/10)))
        elif roll<99:
            self.social_class = "Nobility"
            self.funds.append(roll_d(1000, 4))
        else:
            self.social_class = "Royalty"
            self.funds.apend(roll_d(1000, 5))

    def roll_social_class(self):
        rac = self.race
        roll == roll_d(100,1)
        if race == "Dwarf":
            self.education = "Literate"
            roll_social_class_reg(roll, self)
        elif race == "Elf":
            self.education = "Literate"
            roll_social_class_reg(roll, self)
        elif race == "Human":
            if roll < 11:
                self.social_class = "Slave"
            else:
                roll_social_class_reg(roll, self)
            if roll < 84: 
                self.education = "Illiterate"
            else:
                self.education = "Literate"
        elif roll == "Bugbear":
            if roll<11:
                self.social_class = "Slave"
            else:
                roll_social_class_reg(roll, self)
            if roll<41:
                self.education = "Illiterate"
            else:
                self.education = "Literate"
        elif race == "Kobold":
            if roll<61:
                self.social_class = "Slave"
                self.funds.append(roll_d(20, round(roll/10)))
            roll_social_class_reg(roll, self)
            if not roll==100:
                self.education = "Illiterate"
            else:
                self.education = "Literate"
        # elif race == "Ogre":
        else:
            print(f"Not yet implemented race.")
        print(f"\nSocial class {self.social_class}")
        print(f"\nFunds: {self.funds}")


# TODO
# allergies?
# bad trip effects

class CharacterGUI:
    def __init__(self, master):
        self.master = master
        master.title("Character Roller")

        self.char = Character("Joe")

        # Output box
        self.output = scedtext.ScrolledText(master, width=80, height=30, wrap=tk.WORD)
        self.output.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

        # Buttons
        buttons = [
            ("Race", self.roll_race),
            ("Trait", self.roll_race_trait),
            ("Racism", self.roll_racism),
            ("Sex", self.roll_sex),
            ("Height", self.roll_height),
            ("Weight", self.roll_weight),
            ("Attractive Features", self.attr_features),
            ("Facial Features", self.roll_facial_features),
            ("Freak of Nature", self.roll_freak),
            ("Sexual Traits", self.roll_sexual),
            ("Itoxication", self.roll_intoxication),
            ("Disease", roll_disease),
            ("RESET", self.reset_character)
        ]

        for i, (label, command) in enumerate(buttons):
            tk.Button(master, text=label, width=18, command=command).grid(row=i+1, column=0, sticky="ew", padx=10, pady=2)

    # Redirect print() output to GUI
    def write_output(self, text):
        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)

    def reset_character(self):
        self.char = Character("Joe")
        self.output.delete("1.0", tk.END)
        self.write_output("Character reset.\n")

    # Each method captures print output
    def roll_race(self):
        self.write_output("Rolling race...")
        self.char.roll_race()
        self.write_output(f"Race: {self.char.race}, Subrace: {self.char.subr}\n")

    def roll_race_trait(self):
        self.char.roll_race_trait()
        self.write_output(f"Trait: {self.char.trait}\n")

    def roll_racism(self):
        self.char.roll_racism()
        self.write_output(f"Racism: {self.char.racism}\n")

    def roll_sex(self):
        self.char.roll_sex()
        self.write_output(f"Sex: {self.char.sex}, Gender: {self.char.gender}\n")

    def roll_height(self):
        self.char.roll_height()
        self.write_output(f"Height: {self.char.height}\n")

    def roll_weight(self):
        self.char.roll_weight()
        self.write_output(f"Weight: {self.char.weight}\n")

    def attr_features(self):
        self.char.attr_features()
        self.write_output(f"Most attractive: {self.char.most_attr}, Least attractive: {self.char.least_attr}\n")

    def roll_facial_features(self):
        self.char.roll_facial_features()
        self.write_output(f"Facial features: {self.char.facial_features}\n")

    def roll_freak(self):
        self.char.roll_freak()
        self.write_output(f"Freak of nature: {self.char.freak}\n")

    def roll_sexual(self):
        self.char.roll_sexual()
        self.write_output(f"Sexual features: {self.char.sexual}\n")

    def roll_intoxication(self):
        self.char.roll_intoxication()
        self.write_output(f"Intoxication: {self.char.intoxication}\n")
        # TODO make resolve intoxication method
        self.char.intoxication = []

    def roll_disease(self):
        self.char.roll_disease()

def make_char():
    char = Character("Joe")
    char.roll_race()
    # char.roll_race_trait()
    # char.roll_racism()
    # print(f"\nRolling for sex - gender...")
    # char.roll_sex()
    # print(f"\nRolling for height...")
    # char.roll_height()
    # print(f"\nRolling for weight...")
    # char.roll_weight()
    # char.attr_features()
    # char.roll_facial_features()
    # char.roll_freak()
    # char.roll_sexual()
    # char.roll_intoxication()
    # char.roll_disease()
    # char.roll_skills()
    # char.roll_s_intelligence()
    # char.roll_disposition()
    # char.roll_religion()
    # char.roll_temperament()
    # char.display_temperament()
    # char.roll_mental_illness()
    char.roll_social_class(self)

if __name__ == "__main__":
    # root = tk.Tk()
    # gui = CharacterGUI(root)
    # root.mainloop()
    make_char()
