import day07input
from collections import deque

class Coord:

    def __init__(self, name):
        self.name = name
        self.x = None
        self.y = None
        self.between = None
        self.betwixt = None
        self.x_dist = None
        self.y_dist = None
        self.dist_from = None

class Puzzle:

    def __init__(self, input):
        self.instr_list = input.splitlines()
        self.coord_list = {}

    def parse_instruction(self, instruction):
        node = Coord(instruction[0])
        if instruction[2] == 'at':
            node.x = int(instruction[3].split(",")[0])
            node.y = int(instruction[3].split(",")[1])
        elif instruction[2] == 'between':
            node.between = instruction[3]
            node.betwixt = instruction[5]
        else:
            node.x_dist = int(instruction[2].split(",")[0])
            node.y_dist = int(instruction[2].split(",")[1])
            node.dist_from = instruction[4]
        self.coord_list[node.name] = node

    def parse_coords(self):
        for instr in self.instr_list:
            self.parse_instruction(instr.split())

    def solve_coord(self, coord):
        if coord.x is not None:
            return coord
        elif coord.dist_from is not None:
            if coord.dist_from not in self.coord_list.keys():
                return None
            if self.coord_list[coord.dist_from].x is not None:
                coord.x = self.coord_list[coord.dist_from].x + coord.x_dist
                coord.y = self.coord_list[coord.dist_from].y + coord.y_dist
            return coord
        elif coord.between is not None:
            if coord.between not in self.coord_list.keys() or coord.betwixt not in self.coord_list.keys():
                return None
            if self.coord_list[coord.between].x is not None and self.coord_list[coord.betwixt].x is not None:
                coord.x = (self.coord_list[coord.between].x + self.coord_list[coord.betwixt].x) // 2
                coord.y = (self.coord_list[coord.between].y + self.coord_list[coord.betwixt].y) // 2
            return coord

    def solve_all_coords(self):
        solver = deque()

        for coord in self.coord_list.keys():
            if self.coord_list[coord].x is None:
                solver.append(coord)

        while len(solver) > 0:
            nextup = solver.popleft()
            nextnode = self.coord_list[nextup]
            nextnode = self.solve_coord(nextnode)
            if nextnode is None: # red herring
                continue
            if nextnode.name == 'SHOVEL' and nextnode.x is not None:
                return nextnode
            if self.coord_list[nextnode.name].x is None:
                solver.append(nextup)

    def solve_all_coords_x(self):
        solver = deque()

        for coord in self.coord_list.keys():
            if self.coord_list[coord].x is None:
                solver.append(coord)

        while len(solver) > 0:
            nextup = solver.popleft()
            nextnode = self.coord_list[nextup]
            nextnode = self.solve_coord(nextnode)
            if nextnode is None: # red herring
                continue
            if nextnode.name == 'X' and nextnode.x is not None:
                return nextnode
            if self.coord_list[nextnode.name].x is None:
                solver.append(nextup)

if __name__ == "__main__":
    pt1 = Puzzle(day07input.input)
    pt1.parse_coords()
    shovel = pt1.solve_all_coords()
    print(shovel.x, shovel.y)
    ecks = pt1.solve_all_coords_x()
    print(ecks.x, ecks.y)