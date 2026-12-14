import day04input
from queue import PriorityQueue

class Puzzle:

    def __init__(self, input):
        self.barcodes = input.splitlines()
        self.gigabarcode = "".join(input.split())
        self.total = 0
    
    def compare_char(self, ichar, tchar):
        if tchar == '?' or ichar == '?':
            return True
        return ichar == tchar
    
    def compare_all_relatives(self, pos, seqlen, target):
        expected = target[pos]
        index = pos
        while index < len(target):
            observed = target[index]
            if expected == '?' and observed != '?':
                expected = observed
            if not self.compare_char(expected, observed):
                return index
            index += seqlen
        return -1

    def compare_seqlen(self, seqlen, target):
        for i in range(0, seqlen):
            matchseq = self.compare_all_relatives(i, seqlen, target)
            if matchseq != -1:
                return False
        return True

    def match_target(self, target):
        match = False
        len = 0
        while not match:
            len += 1
            match = self.compare_seqlen(len, target)

        return len
            

if __name__ == "__main__":
    pt1 = Puzzle(day04input.input)
    ind = pt1.compare_seqlen(2, 'o??v???y')
    # print(ind)
    print(pt1.match_target(pt1.gigabarcode))
