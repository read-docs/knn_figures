import math

k = 3
file = open("figures.csv")
data = file.read()

data = data.split("\n")
data = data[1:]
dictData = {}

s = input("Input your gender (male/female): ").strip().lower()
if s == "male":
    s = 1
else:
    s = 0
a = float(input("Input your age: "))
w = float(input("Input your weight: "))
h = float(input("Input your height: "))
bfp = float(input("Input your body fat percentage: "))
bmi = float(w / (h / 100) ** 2)
userData = [s, a, w, h, bfp, bmi]
neighbours = {}

for i in range(len(data)):
    line = data[i].split(",")
    if line[0] == "male":
        line[0] = 1
    else:
        line[0] = 0
    dictData[str(i)] = {"data": line}


def calculate(s2, a2, w2, h2, bfp2, bmi2, i):
    s1 = float(userData[0])
    a1 = float(userData[1])
    w1 = float(userData[2])
    h1 = float(userData[3])
    bfp1 = float(userData[4])
    bmi1 = float(userData[5])

    result = math.sqrt(
        math.pow((s2 - s1), 2)
        + math.pow((a2 - a1), 2)
        + math.pow((w2 - w1), 2)
        + math.pow((h2 - h1), 2)
        + math.pow((bfp2 - bfp1), 2)
        + math.pow((bmi2 - bmi1), 2)
    )
    neighbours[str(i)] = {"result": result}


for i in range(len(dictData)):
    s2 = dictData[str(i)]["data"][0]
    a2 = dictData[str(i)]["data"][1]
    w2 = dictData[str(i)]["data"][2]
    h2 = dictData[str(i)]["data"][3]
    bfp2 = dictData[str(i)]["data"][4]
    bmi2 = dictData[str(i)]["data"][5]
    calculate(float(s2), float(a2), float(w2), float(h2), float(bfp2), float(bmi2), i)

bestResults = []
bestResult = float("inf")
for i in range(k):
    bestResult = float("inf")
    bestResultI = None
    for j in range(len(neighbours)):
        if neighbours[str(j)]["result"] < bestResult:
            if not (j in bestResults):
                bestResult = neighbours[str(j)]["result"]
                bestResultI = j
    bestResults.append(bestResultI)


figures = []
for i in bestResults:
    figures.append(dictData[str(i)]["data"][6])

countingDict = {}
for string in figures:
    if string in countingDict:
        countingDict[string] += 1
    else:
        countingDict[string] = 1
maxCount = None

for string in countingDict:
    if maxCount is None:
        maxCount = string
    if countingDict[string] > countingDict[maxCount]:
        maxCount = string
print(maxCount)
