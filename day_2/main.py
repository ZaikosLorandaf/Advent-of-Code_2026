#! /usr/bin/python3
import collections

## order: r o y g b v

def doMath(pos,n,o):
    if n > o:
        pos += n - o
    else:
        pos += 6 - (o - n)
    return pos

def newString(points):
    for commands in points:
        r = 'r' * points['r']
        o = 'o' * points['o']
        y = 'y' * points['y']
        g = 'g' * points['g']
        b = 'b' * points['b']
        v = 'v' * points['v']
    string = r + v + b + g + y + o
    return string





if __name__ == "__main__":
    pos = 0
    prevchar = 'r'
    mapping = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    with open("./input.txt","r") as file:
        raw_points = file.read()
    points = collections.Counter(raw_points)
    for char in raw_points:
        if (char < 'a' or char > 'z'):
            break
        pos = doMath(pos,mapping[char],mapping[prevchar])
        prevchar = char
    print(pos)

    commands = newString(points)
    pos = 0
    prevchar = 'r'
    for char in commands:
        if (char < 'a' or char > 'z'):
            break
        pos = doMath(pos,mapping[char],mapping[prevchar])
        prevchar = char
    print(pos)


