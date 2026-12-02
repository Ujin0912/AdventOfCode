# This is a sample Python script.
from calendar import error
import numpy as np

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


list1 = []
# list1 = [(0,0)]
list2 = []
f = open("resources/input_01")
for i in f.readlines():
    list2 = np.append(list2, np.array([i]))

# tmp = [0,3,2]
# print("index of 3:")
# print(tmp.index(3))
# print("index of 4:")
# print(tmp.index(4))

counter = 0
found = False
list1.append([list2[0], 1])
for i in list2[1:]:
    found = False
    # print(counter)
    for k in list1:
        if k[0] == i:
            index = (list1.index(k))
            list1[index][1] += 1
            found = True
    if found == False:
        list1.append([i, 1])
    # counter += 1



print("New list:")
for i, j in list1:
    print(i, j)

# 1. Nummern nach Haeufigkeit
# if list2.

# 2. drei groessten Zahlen rausfinden

largestIndices = [[0,0],[0,0],[0,0]]
smallestIndex = 0
for [i,j] in list1:
    if j > largestIndices[0][1]:
        largePair = [i,j]
        if j > largestIndices[2][1]:
            largestIndices[0] = largestIndices[1]
            largestIndices[1] = largestIndices[2]
            largestIndices[2] = largePair
        elif j > largestIndices[1][1]:
            largestIndices[0] = largestIndices[1]
            largestIndices[1] = largePair
        else:
            largestIndices[0] = largePair
        oldindex = smallestIndex
        if largestIndices[smallestIndex][1] > largestIndices[0][1]:
            smallestIndex = 0
        elif largestIndices[smallestIndex][1] > largestIndices[1][1]:
            smallestIndex = 1
        elif largestIndices[smallestIndex][1] > largestIndices[2][1]:
            smallestIndex = 2

SmallestIndices = [[0,100],[0,100],[0,100]]

for [i,j] in list1:
    if j < SmallestIndices[0][1]:
        smallPair = [i,j]
        if j < SmallestIndices[2][1]:
            SmallestIndices[0] = SmallestIndices[1]
            SmallestIndices[1] = SmallestIndices[2]
            SmallestIndices[2] = smallPair
        elif j < SmallestIndices[1][1]:
            SmallestIndices[0] = SmallestIndices[1]
            SmallestIndices[1] = smallPair
        else:
            SmallestIndices[0] = smallPair
        # oldindex = smallestIndex
        # if largestIndices[smallestIndex][1] > largestIndices[0][1]:
        #     smallestIndex = 0
        # elif largestIndices[smallestIndex][1] > largestIndices[1][1]:
        #     smallestIndex = 1
        # elif largestIndices[smallestIndex][1] > largestIndices[2][1]:
        #     smallestIndex = 2


print("Largest Indices:")
print(largestIndices)
# 3. Multiplizieren

print("Smallest Indices:")
print(SmallestIndices)




def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
