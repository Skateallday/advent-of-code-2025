

def index():

    with open('data.txt', 'r') as f:
        array = [line.strip() for line in f if line.strip()]

    order = ['r', 'o', 'y', 'g', 'b', 'v']
    customOrder = ['r', 'v', 'b', 'g', 'y', 'o']
    orderMap = {val : i for i, val in enumerate(customOrder)}


    totaldistance = 0
    currentIndex = 0
    print(currentIndex)
    foundIndex = 0


    for i in range(len(array)):
        chars = list(array[i])
        sortedChars = sorted(chars, key=lambda x:orderMap[x])
        for char in sortedChars:
            
            foundIndex = order.index(char)
            tempdistance = ((currentIndex - foundIndex) *-1)
            if tempdistance <= 0:
                tempdistance = tempdistance+6
            totaldistance = totaldistance + tempdistance
            currentIndex = foundIndex
        print(totaldistance)

index()