from collections import Counter
import heapq

def index():

    with open('data.txt', 'r') as f:
        array = [line.strip() for line in f if line.strip()]

        counts = Counter(array)

        least_common = heapq.nsmallest(3, counts, key=counts.get)



    print(least_common)

index()