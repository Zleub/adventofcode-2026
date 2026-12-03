test_files = [
    "./test_one_tree/small_test_0",
    "./test_one_tree/small_test_1",
    "./test_one_tree/small_test_2",
    "./test_one_tree/small_test_3",
    "./test_two_tree/medium_test_0",
    "./big_test_0",
    "./input"
]

def countTrees(input):
    lines = input.split("\n")
    h = len(lines) - 1
    w = len(lines[0]) - 1

    if h != w:
        exit(-1)

    index = 0
    current = w
    found = 0
    while current > 0:
        # print(current, w - current)

        for w_offset in range(w - current + 1):
            for h_offset in range(w - current + 1):
                
                # print("check ", w_offset, h_offset)
                # print("check ", w_offset, h_offset + current)
                # print("check ", w_offset + current, h_offset)
                # print("check ", w_offset + current, h_offset + current)
                if  lines[w_offset][h_offset] == "#" and \
                    lines[w_offset][h_offset +     current] == "#" and \
                    lines[w_offset +     current][h_offset] == "#" and \
                    lines[w_offset +     current][h_offset +     current] == "#":
                    # print("found")
                    found += 1
        
        current -= 1

    print("total found: ", found)

def countRotatedTrees(input):
    lines = input.split("\n")
    h = len(lines) - 1
    w = len(lines[0]) - 1

    if h != w:
        print("error : not a squared map")
        exit(-1)

    index = 0
    current = w
    found = 0
    while current > 0:
        # print(current, w - current)

        for w_offset in range(w - current + 1):
            for h_offset in range(w - current + 1):
                for rotated_offset in range(current):
                    # print("w_offset", w_offset)
                    # print("h_offset", h_offset)
                    # print("rotated_offset ", rotated_offset)

                    # print("check ", w_offset, h_offset + rotated_offset) # [0,0]
                    # print("check ", w_offset + rotated_offset, h_offset + current) # [0,1]
                    # print("check ", w_offset + current - rotated_offset, h_offset) # [1,0]
                    # print("check ", w_offset + current, h_offset + current - rotated_offset) # [1,1]
                    if (max(w_offset, h_offset + rotated_offset, w_offset + rotated_offset, h_offset + current, w_offset + current - rotated_offset, h_offset, w_offset + current, h_offset + current - rotated_offset)) > w or \
                        (min(w_offset, h_offset + rotated_offset, w_offset + rotated_offset, h_offset + current, w_offset + current - rotated_offset, h_offset, w_offset + current, h_offset + current - rotated_offset)) < 0:
                        continue

                    if  lines[w_offset][h_offset + rotated_offset] == "#" and \
                        lines[w_offset + rotated_offset][h_offset + current] == "#" and \
                        lines[w_offset + current - rotated_offset][h_offset] == "#" and \
                        lines[w_offset + current][h_offset +     current - rotated_offset] == "#":
                        # print("found")
                        found += 1
        
        current -= 1

    print("total found: ", found)

if __name__ == "__main__":
    for file in test_files:
        with open(file) as f:
            print(file)
            content = f.read()
            countTrees(content)
            countRotatedTrees(content)

    # with open("./rotated_tree/test") as f:
    #     countRotatedTrees(f.read())

    # with open("./rotated_tree/test_2") as f:
    #     countRotatedTrees(f.read())