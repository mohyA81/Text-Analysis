import re

text = input("Enter your text: \n")

words = re.findall(r"\w+", text)
sentences = re.split(r"[.!?]", text)

print("\n Number of words:", len(words))
print("Number of sentences:", len([s for s in sentences if s.strip()]))
print("Number of letters:", len("".join(words)))
