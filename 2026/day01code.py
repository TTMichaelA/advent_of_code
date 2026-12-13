import day01input

class Puzzle:

    def __init__(self, raw):
        self.raw = raw.splitlines()
        self.cnt = dict()
    
    def count_nums(self):
        for line in self.raw:
            if len(line) == 0:
                continue
            if line in self.cnt.keys():
                self.cnt[line] += 1
            else:
                self.cnt[line] = 1

    def report_pt1(self):
        sort_list = list(sorted(self.cnt.items(), key = lambda count: count[1], reverse=True))
        # print(sort_list)
        return int(sort_list[0][0]) * int(sort_list[1][0]) * int(sort_list[2][0])

    def report_pt2(self):
        sort_list = list(sorted(self.cnt.items(), key = lambda count: count[1], reverse=False))
        # print(sort_list)
        return int(sort_list[0][0]) * int(sort_list[1][0]) * int(sort_list[2][0])

if __name__ == "__main__":
    pt1 = Puzzle(day01input.input)
    # print(pt1.raw)
    # print(pt1.cnt)
    pt1.count_nums()
    # print(pt1.cnt)
    ans1 = pt1.report_pt1()
    print(ans1)
    ans1 = pt1.report_pt2()
    print(ans1)
