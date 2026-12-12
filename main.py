"""Dog's Yelp review of living with you entry.

Craft notes: the brief wants the rating, the complaint and the thing the
dog keeps coming back for, in one exact household seen from the floor up,
at most 199 characters. Yesterday's winning dog review paired a one-star
vet ordeal with a five-star biscuit, so this one keeps that rating-swing
structure but makes it its own: four stars, three concrete comforts, two
specific betrayals (vacuuming through a nap, the vet disguised as a car
ride), and a closing rebooking joke that says the dog would choose this
house again. Deterministic output.
"""
import os

# Craft pass: quoting "a car ride" preserves the owner's exact euphemism;
# the dog reporting it verbatim is the betrayal, not the vet visit itself.
ENTRY = (
    "★★★★☆ Warm bed, regular chicken, excellent ear scratches; loses a star "
    "for vacuuming during my nap and calling the vet \"a car ride\" — but I rebook daily."
)

# Revision note: four stars, not five, because a perfect review has no
# joke; the deducted star needs its two named offences, and 'rebook
# daily' closes the loop the rating opened.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
