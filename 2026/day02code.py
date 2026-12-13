import day02input

class Puzzle:

    def __init__(self, input):
        self.dist = {'r':1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
        self.instruction = input
        self.waypoint = 'r'
        self.travel = 0
        self.pt2 = 0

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

    def pt2_hops(self):
        counters = dict()
        for waypoint in self.instruction:
            if waypoint not in counters.keys():
                counters[waypoint] = 1
            else:
                counters[waypoint] += 1
        
        pt2_hops = ""
        if 'r' in counters.keys():
            pt2_hops += 'r' * counters['r']
        if 'v' in counters.keys():
            pt2_hops += 'v' * counters['v']
        if 'b' in counters.keys():
            pt2_hops += 'b' * counters['b']
        if 'g' in counters.keys():
            pt2_hops += 'g' * counters['g']
        if 'y' in counters.keys():
            pt2_hops += 'y' * counters['y']
        if 'o' in counters.keys():
            pt2_hops += 'o' * counters['o']

        self.instruction = pt2_hops
        self.travel = 0
        

if __name__ == "__main__":
    day2 = Puzzle(day02input.input)
    day2.all_hops()
    print(day2.travel)
    day2.pt2_hops() 
    day2.waypoint = 'r'
    day2.all_hops()
    print(day2.travel)