import day03input

class Puzzle:

    def __init__(self, input):
        self.grid = input.splitlines()
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])
        self.trees = 0
    
    def check_square(self, top, left, size):
        if top + size >= self.rows:
            return False
        if left + size >= self.cols:
            return False
        
        if self.grid[top + size][left] == '.':
            return False
        if self.grid[top][left + size] == '.':
            return False
        if self.grid[top + size][left + size] == '.':
            return False
        return True
    
    def scan_squares(self):
        for i in range(self.rows):
            for j in range(self.cols):
                if self.grid[i][j] == '#':
                    for k in range(1, self.cols - j):
                        self.trees += self.check_square(i, j, k)
    
    def scan_rhomboids(self):
        for i in range(self.rows):
            for j in range(self.cols):
                if self.grid[i][j] == '#':
                    for k in range(1,self.cols):
                        for ell in range(1,self.rows):
                            self.trees += self.check_rhombus(i, j, k, ell)
    
    def check_rhombus(self, top, left, vert, lat):
        nextvert = top + vert
        nextlat = left + lat
        if nextvert < 0 or nextlat < 0:
            return False
        if nextvert >= self.rows or nextlat >= self.cols:
            return False
        if self.grid[nextvert][nextlat] == '.':
            return False
        
        nextvert += lat
        nextlat -= vert
        if nextvert < 0 or nextlat < 0:
            return False
        if nextvert >= self.rows or nextlat >= self.cols:
            return False
        if self.grid[nextvert][nextlat] == '.':
            return False
        
        nextvert -= vert
        nextlat -= lat
        if nextvert < 0 or nextlat < 0:
            return False
        if nextvert >= self.rows or nextlat >= self.cols:
            return False
        if self.grid[nextvert][nextlat] == '.':
            return False
        # print(top, left, vert, lat)
        return True
    

if __name__ == "__main__":
    pt1 = Puzzle(day03input.input)
    pt1.scan_squares()
    print(pt1.trees)
    pt1.scan_rhomboids()
    print(pt1.trees)

