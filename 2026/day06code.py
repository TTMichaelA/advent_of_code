import day06input
import re
from collections import deque

class Puzzle:

    def __init__(self, input):
        self.lightlist = input.splitlines()
        self.lights = dict()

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

if __name__ == "__main__":
    pt1 = Puzzle(day06input.input)
    pt1.fill_lightlist()
    print("zombocom")
    print(pt1.find_middle())
    pt2 = Puzzle(day06input.input)
    pt2.fill_lightlist()
    print(len(pt2.lights))
    print(len(pt2.lights) ** 0.5)


