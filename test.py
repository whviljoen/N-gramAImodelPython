import random

def find_next_char(current_char, word_so_far, temperature):

    total_value = 0

    current_char = current_char.rjust(4, '^')

    for key in b:
        if "".join(key[0]) == current_char:
            weight = b[key] ** (1/temperature)
            total_value += weight
            
    if total_value == 0:
        return word_so_far + " (Stopped: Combination not found)"

    r = random.uniform(0, total_value)

    running = 0

    for key in b:
        if "".join(key[0]) == current_char:
            weight = b[key] ** (1/temperature)
            running += weight

            if r <= running:

                next_char = key[1]

                if next_char == '.':
                    return word_so_far

                return find_next_char(
                    (word_so_far + next_char)[-4:],
                    word_so_far + next_char, temperature
                )

words = open("names.txt", "r").read().splitlines()
words = [w.lower() for w in words]

Wordlists = []
b = {}
old_list = []

for w in words:
    splitWord = w.split(' ')
    old_list.append(splitWord)
    for s in splitWord:
        s += '.'
        s = "^^^" + s
        Wordlists.append(s)

new_list = [item for sublist in old_list for item in sublist]

for j in Wordlists:
    for char1, char2, char3, char4, char5 in zip(j, j[1:], j[2:], j[3:], j[4:]):
        ngram = ((char1, char2, char3, char4), (char5))
        b[ngram] = b.get(ngram, 0) + 1


temperature = 2
lookup = " "
tries = 0
total_tries = 0
amount_of_tests = 100
current_test = 0
results = []

first_char = input("Type a name or surname you want to search for and find how many tries it will take to generate: ")

for w in new_list:
    if first_char == w:
        while current_test < amount_of_tests:
            tries = 0
            lookup = ""
            
            while lookup != first_char:
                lookup = find_next_char(first_char[0:3], first_char[0:3], temperature)
                tries += 1
                
            total_tries += tries
            current_test += 1
            results.append(tries)
            print(current_test)
        print(f"avg amount of tries where hits took place for {first_char}: {total_tries/amount_of_tests}\nAmount of tries: {total_tries}")
        print("Min tries: " + str(min(results)))
        print("Max tries: " + str(max(results)))
        print("Amount of tests: " + str(amount_of_tests))
        break
else:
    print("Name is not in list")

