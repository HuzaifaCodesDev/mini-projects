import random
a = [
    "khan",
    "don",
    "baji",
    "rao",
"mastani",
    "love",
    "donkey"
]
b = [
    "fighting",
    "running",
    "into the bus",
    "going to ",
    "kicking"
]

c = [
    "sports room",
    "dehli gate",
    "multn",
    "plate of pista",
    "cricrkt bate"
]

while True:
    name = random.choice(a)
    action = random.choice(b)
    things = random.choice(c)

    heading = f"BREAKING NEWS: {name} {action} {things}"
    print("\n"+ heading)
     
    user_int = input("\nDO you want to generate more (yes/no)").lower()
    if user_int == "no":
      break

