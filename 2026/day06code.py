import day06input
import re
import copy
from collections import deque

class Puzzle:

    def __init__(self, input):
        self.lightlist = input.splitlines()
        self.lights = dict()
        self.grid = []
        self.size = 0
        self.assigned = set()

    def fill_lightlist(self):
        for line in self.lightlist:
            splitline = re.split(r"[-,]", line)
            firstlight = int(splitline[0])
            if firstlight not in self.lights.keys():
                self.lights[firstlight] = set()

            for _ in splitline[1:]:
                nextlight = int(_)
                if nextlight not in self.lights.keys():
                    self.lights[nextlight] = set()
                
                self.lights[nextlight].add(firstlight)
                self.lights[firstlight].add(nextlight)
        # print(self.lights)

    def trim_lights(self):
        edge_lights = deque()
        for light in self.lights.keys():
            if len(self.lights[light]) <= 2:
                edge_lights.append(light)

        while len(edge_lights) > 0:
            trimlight = edge_lights.pop()
            del self.lights[trimlight]
            for _ in self.lights.keys():
                self.lights[_].discard(trimlight)
        

    def find_middle(self):
        while len(self.lights) > 1:
            self.trim_lights()

        mid = ''
        for _ in self.lights.keys():
            mid = _

        return mid

    def make_grid(self):
        n_lights = len(self.lights)
        side = int(n_lights ** 0.5)
        self.grid = [[() for _ in range(side)] for _ in range(side)]

    def get_size(self):
        n_lights = len(self.lights)
        self.size = int(n_lights ** 0.5)
        
    def fill_grid(self):
        for i in range(self.size):
            for j in range(self.size):
                self.grid[i][j] = self.find_alignment(i, j)


    def find_alignment(self, i, j):
       # idk why i did it this way. why god. i started with good intentions.
       for light in self.lights.keys():
            if light in self.assigned:
                continue
            if i == j == 0:
                if len(self.lights[light]) == 2:
                    self.assigned.add(light)
                    return light
            if i == 0:
                if j == self.size -1:
                    if len(self.lights[light]) == 2 and self.grid[i][j-1] in self.lights[light]:
                        self.assigned.add(light)
                        return light
                if len(self.lights[light]) == 3 and self.grid[i][j-1] in self.lights[light]:
                    self.assigned.add(light)
                    return light
            if i == self.size - 1:
                if j == 0:
                    if len(self.lights[light]) == 2 and self.grid[i-1][j] in self.lights[light]:
                        self.assigned.add(light)
                        return light
                if j == self.size -1:
                    if len(self.lights[light]) == 2 and self.grid[i][j-1] in self.lights[light] and self.grid[i-1][j] in self.lights[light]:
                        self.assigned.add(light)
                        return light
                
                if len(self.lights[light]) == 3 and self.grid[i][j-1] in self.lights[light]  and self.grid[i-1][j] in self.lights[light]:
                    self.assigned.add(light)
                    return light
            if j == 0 or j == self.size - 1:
                if len(self.lights[light]) == 3  and self.grid[i-1][j] in self.lights[light]:
                    self.assigned.add(light)
                    return light     
            if len(self.lights[light]) == 4  and self.grid[i][j-1] in self.lights[light]  and self.grid[i-1][j] in self.lights[light]:
                self.assigned.add(light)
                return light
            if i == j == self.size -1:
                if len(self.lights[light]) == 2:
                    return light

    def rotate_90_degrees(self):
        newgrid = copy.deepcopy(self.grid)
        for i in range(len(self.grid)):
            for j in range(len(self.grid)):
                newgrid[i][j] = self.grid[self.size - j - 1][i]
        self.grid = newgrid

if __name__ == "__main__":
    pt1 = Puzzle(day06input.input)
    pt1.fill_lightlist()
    print("zombocom")
    print(pt1.find_middle())
    pt2 = Puzzle(day06input.input)
    pt2.fill_lightlist()
    print(len(pt2.lights))
    print(len(pt2.lights) ** 0.5)
    pt2.make_grid()
    pt2.get_size()
    pt2.fill_grid()
    print(pt2.grid[0:3])
    print(pt2.grid[20][20])
    print("no rotation")
    for i in range(41):
        for j in range(41):
            if pt2.grid[i][j] in (1, 2, 3, 2026):
                print(pt2.grid[i][j], "at", i,j)
    pt2.rotate_90_degrees()
    print("90 degrees rotation")
    for i in range(41):
            for j in range(41):
                if pt2.grid[i][j] in (1, 2, 3, 2026):
                    print(pt2.grid[i][j], "at", i,j)
    pt2.rotate_90_degrees()
    print("180 degrees rotation")
    for i in range(41):
            for j in range(41):
                if pt2.grid[i][j] in (1, 2, 3, 2026):
                    print(pt2.grid[i][j], "at", i,j)
    pt2.rotate_90_degrees()
    print("270 degrees rotation")
    for i in range(41):
            for j in range(41):
                if pt2.grid[i][j] in (1, 2, 3, 2026):
                    print(pt2.grid[i][j], "at", i,j)

