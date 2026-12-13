import day02input

class Puzzle:

    def __init__(self, input):
        self.dist = {'r':1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
        self.instruction = input
        self.waypoint = 'r'
        self.travel = 0

    def hop(self, next):
        if next == self.waypoint:
            self.travel += 6
            return
        self.travel += (self.dist[next] - self.dist[self.waypoint]) % 6
        self.waypoint = next
        return

    def all_hops(self):
        for instruction in self.instruction:
            self.hop(instruction)


if __name__ == "__main__":
    pt1 = Puzzle(day02input.input)
    pt1.all_hops()
    print(pt1.travel)