waypoints = "roygbv"

def getDistance(input):
    distance = 0
    index = 0
    for c in input:
        next_index = waypoints.index(c)
        distance += next_index - index if next_index > index else len(waypoints) - index + next_index
        index = next_index

    return distance



with open("./input") as f:
    program = f.read()
    print(getDistance(program))

    prority_waypoints = "rvbgyo"
    rearranged = sorted(program, key=lambda x : prority_waypoints.index(x))
    print(getDistance(rearranged))
