word = str(input("Please enter a word"))

letter = str(input("What letter would you like to check"))

count = 0


for i in word:
    if i == letter:
        count += 1

print(count)