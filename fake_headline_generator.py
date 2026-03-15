# 1. Import the Random Module
import random

# 2. create subject
subject = [
    "Shahrukh khan",
    "Virat Kohli",
    "Nirmala Sitaraman",
    "A mumbai cat",
    "A group of monkeys",
    "pm modi",
    "Ajay Devgan"
]

actions = [
    "launches",
    "cancels",
    "dance with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at red fort",
    "in mumbai local train",
    "a plate of samosa",
    "inside parliament",
    "at ganga ghat",
    "during IPL Match",
    "at india gate"
]

# 3. start the headline generation loop
while True:
    s = random.choice(subject)
    a = random.choice(actions)
    p = random.choice(places_or_things)
    
    headline = f" BREAKING NEWS: {s} {a} {p} "
    print("\n" + headline)
    
    user_input = input("\n Do you want another headline?? (yes/no) ") .strip().lower()
    if user_input =="no":
        break
    
# 4. Print Goodbye Message
print("\n Thanks for using the fake news headline generator. Have a fun day")