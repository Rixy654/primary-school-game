"""
THE EXCUSE MACHINE
Change the words below, then press Run again.
"""
import random
import time

# ============ CHANGE THESE AND RUN AGAIN ============
START = "Sorry Mr Bowden, my homework is gone because"

WHO = [
   "My dog",
   "My capybara",
   "The bin",
   "A dead tiger",
   "The muffin man",
   "A mermaid",
   "The annoying Brody",
]

DID = [
    "Teleported it to the edge of the omniverse",
    "Threw it in the bin",
    "Ate it",
    "Shoves it down Finley T-sirt",
    "Abuse my alien enemy",
    "Beat it into submission",
    "Put it on Marks"
]

WHERE = [
    "Pacific Ocean",
    "Zombie Apocolipse",
    "Mariana Trench",
    "Police station"
    "Field with cows",
    "Monkey enclosure",
    "Meat grinder",
    "Sewer"
]

HOW_MANY = 100           # how many excuses to write (try 5, 100, 2000)
# ====================================================


# ---- Getting ready (you can ignore this bit) ----
if HOW_MANY > 2000:
    print("Whoa,", HOW_MANY, "is a LOT of excuses. I'll write 2000 instead.")
    print()
    HOW_MANY = 2000
stopwatch = time.perf_counter()


# ---- The five lines of magic ----
for number in range(HOW_MANY):
    who = random.choice(WHO)
    did = random.choice(DID)
    where = random.choice(WHERE)
    print(START, who, did, where + ".")


# ---- Showing off ----
seconds = time.perf_counter() - stopwatch
print()
print("I know", len(WHO) * len(DID) * len(WHERE), "different excuses.")
if HOW_MANY > 1 and seconds < 0.01:
    print("I wrote", HOW_MANY, "of them in less than a hundredth of a second.")
elif HOW_MANY > 1:
    print("I wrote", HOW_MANY, "of them in", round(seconds, 2), "seconds.")
