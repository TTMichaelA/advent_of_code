import day01input

class Puzzle:

    def __init__(self, raw):
        self.raw = raw.splitlines()
        self.cnt = dict()
    
    def count_nums(self):
        for line in self.raw:
            if line in self.cnt.keys():
                self.cnt[line] += 1
            else:
                self.cnt[line] = 1

    def report(self):
        sort_list = list(sorted(self.cnt.items(), key = lambda count: count[1], reverse=True))
        print(sort_list)
        return int(sort_list[0][0]) * int(sort_list[1][0]) * int(sort_list[2][0])

if __name__ == "__main__":
    pt1 = Puzzle(day01input.test)
    # print(pt1.raw)
    # print(pt1.cnt)
    pt1.count_nums()
    print(pt1.cnt)
    ans = pt1.report()
    print(ans)
