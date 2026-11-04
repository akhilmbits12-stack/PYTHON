line = input("Enter the line: ")
count = {}

sentence = line.split()

for word in sentence:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

for K, V in count.items():
    print(K, V)

