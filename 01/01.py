# load input into list
with open("input.txt", "r") as file:
    ids = file.read().splitlines()

# count each ID
countids = {}

for id in ids:
    if id not in countids:
        countids[id] = 1
    else:
        countids[id] += 1

# sort according to number of occurences
sorted_ids = sorted(countids.items(), key=lambda item: item[1], reverse=True)
topthree = sorted_ids[:3]

# calculate answer
sum = 1
for key, value in topthree:
    sum *= int(key)
print(sum)