# seed game for grandma
file_path = "inputs.txt"

names = []
guesses = []
correct = [94164, 63244, 79080, 19827, 39261]
unsorted = []
rankings = []

both = {}

with open(file_path, 'r') as file:
    for line in file:
        line = line[0:len(line)-1]
        if line == "":
            continue # catch for blank lines inbetween
        
        elif line.isnumeric():
            guesses.append(line)
        
        else:
            names.append(line)

for i in range(len(guesses)):
    both.update({names[i]:guesses[i]})


# get the amount off they are for each number
# get the closest number
# test to see if they're on the board. board is just top 5 people. NO REPEATS!!!

for person, guess in both.items():
    off = 999999
    crr = 0
    for number in correct:
        if abs(int(guess) - number) < off:
            off = abs(int(guess) - number) # gets the closest guess
            crr = number # gets the number they were close to
    unsorted.append([person, int(guess), off, crr]) # add to the unsorted ranking

def sort_function(a): # sort function to sort the list
    return a[2]

rankings = sorted(unsorted, key = sort_function) # sort list into rankings

numbers_seen = [] # numbers already seen by the program
for list in rankings: # for each list in rankings list
    if list[3] in numbers_seen: # check to see if number is already seen
        continue
    else:
        print(list[0] + " won number " + str(list[3]) + " with zip code " + str(list[1])+ "!") # if not seen, show number
        numbers_seen.append(list[3]) # add the number to the seen list
