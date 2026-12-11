#! /bin/python3

def fileTo2DArray(source = './input.txt'):
    newMap = []
    with open(source) as f:
        for l in f:
            r = []
            for c in l[:-1]:
                if c == '.':
                    r.append(0)
                elif c == '#':
                    r.append(1)
                else:
                    break
            newMap.append(r)
    return newMap

def checkTopLeft(m):
    squares = 0
    for i, line in enumerate(m[:-1]):
        for j, val in enumerate(line[:-1]):
            if val == 1:
                # checkTopRight(i,j,m)
                squares += checkTopRight(i,j,m)
                squares += checkCrooked(i,j,m)
    return squares

def checkTopRight(i1,j1,m):
    squares = 0
    for j2 in range(j1+1,len(m)):
        if m[i1][j2] == 1 and checkSq(i1,j1,j2,m):
            squares += 1
    return squares

def checkSq(i12, j13, j24, m):
    if (m[i12][j13] and m[i12][j24] != 1): return False
    i34 = i12 + (j24 - j13)
    if i34 >= len(m): return False
    return (m[i34][j13] and m[i34][j24]) == 1


def checkCrooked(i1,j1,m):
    squares = 0
    for i2 in range(i1+1,len(m)):
        for j2 in range(len(m)):
            if m[i2][j2] == 1:
                searchCrookedSq(i1,j1,i2,j2,m)
    return squares

def searchCrookedSq(i1,j1,i2,j2,m):
    return


if __name__ == "__main__":
    # mapArray = fileTo2DArray()
    mapArray = fileTo2DArray('./input_test.txt')
    sq = checkTopLeft(mapArray)
