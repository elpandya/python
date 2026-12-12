a = [90,87,92,68,70,73,100]
def linear (data, target):
    n = len(data)
    for i in range (n):
        if data[i] == target:
            return i
    return -1
print ('70 terletak pada', linear (a, 70))
print ('68 terletak pada', linear (a, 68))
print ('56 terletak pada', linear (a, 56))