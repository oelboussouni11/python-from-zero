# Open a .txt file of your choice
# Read all its text
# Count how often each word appears
# Print the 10 most common words with their counts
import string
try:
  with open("sample.txt") as file:
    text = file.read().lower()
except FileNotFoundError:
  print("File not found please try a correct path.")
  exit()

dict = {}
words = text.split()
for word in words:
  word = word.strip(string.punctuation)
  if word in dict:
    dict[word] += 1
  else:
    dict[word] = 1

counts = dict.items()


top_10 = sorted(counts, key= lambda pair: pair[1], reverse=True)[:10]

print(top_10)



