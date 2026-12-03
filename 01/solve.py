def getFrequencies():
    frequencies = {}
    with open("./input") as f:
        for i in f.read().split("\n"):
            frequencies[i] = frequencies[i] + 1 if i in frequencies else 1
    return frequencies

def getAnswer(resolver):
    frequencies = getFrequencies()
    answer = 1
    for _ in range(3):
        top = resolver(frequencies, key=lambda k: frequencies[k])
        print(top)
        frequencies.pop(top)
        answer *= int(top)

        
    print(answer)

if __name__ == "__main__":
    getAnswer(max)
    getAnswer(min)