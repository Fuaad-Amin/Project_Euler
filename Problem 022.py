# This is another brute force problem. There really is no way around brute force since the answer is dependant on the names, not something that can be generated.

from pathlib import Path

path = Path(__file__).resolve().parent / "text_files" / "0022_names.txt"

# This provides the score of each word while the loop below multiplies each one by their index and then returns the total
def score(name):
    return sum(ord(letter) - 96 for letter in name)

with open(path) as file:
    names = file.read().replace('"', '').lower().split(",")
    i = 0
    total = 0
    for name in names:
        i+=1
        total += i*score(name)

print(total)