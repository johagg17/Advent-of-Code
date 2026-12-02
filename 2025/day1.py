import os


def readIntoList(file):
    list_ = []
    with open(file) as f:
        for line in f:
            if line[0] == "L":
                line = -int(line[1:])
            else:
                line = int(line[1:])
            list_.append(line)

    return list_

def Part1(list_):
    dialPoint = 50
    numOfZeros = 0
    for value in list_:
        dialPoint += value
        dialPoint = dialPoint % 100
        if dialPoint == 0:
            numOfZeros+=1

    return dialPoint, numOfZeros

def Part2(list_):
    dialPoint = 50
    numZeros = 0
    maxMod = 100
    minMod = 0
    valueBeforeMod = dialPoint
    for value in list_:
        print("dialpoint: ",dialPoint, "value: ",value)
        dialPoint += value
        if dialPoint >= maxMod:
            numZeros+=1
        elif dialPoint < minMod:
            numZeros+=1 
        dialPoint = dialPoint % maxMod
        print("final dialpoint: ",dialPoint)
        print("numzeros: ",numZeros)

    return dialPoint, numZeros

if __name__=="__main__":
    
    file = "input/day1test.txt"
    list_ = readIntoList(file)
    part1 = Part1(list_)
    print("Part1: ",part1[1])

    print()
    part2 = Part2(list_)
    print("Part2: ",part2[1])
    