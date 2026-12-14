import day04input
from queue import PriorityQueue

class Puzzle:

    def __init__(self, input):
        self.barcodes = input.splitlines()
        self.gigabarcode = "".join(input.split())
        self.total = 0
    
    def repeat_instruction(self, instruction, target):
        n_repeats = len(target) // len(instruction)
        return instruction * n_repeats + instruction
    
    def compare_char(self, ichar, tchar):
        if tchar == '?':
            return True
        return ichar == tchar
    
    def compare_repeat(self, instr_set, target):
        for i in range(len(target)):
            if not self.compare_char(instr_set[i], target[i]):
                return i
        return -1
    
    def compare_instruction(self, instr, target):
        repeat = self.repeat_instruction(instr, target)
        return self.compare_repeat(repeat, target)
    
    def add_instruction(self, instruction):
        new_instr = []
        for i in ['r','o','y','g','b','v']:
            new_instr.append(instruction + i)
        return new_instr
    
    def find_num(self, target):
        search = PriorityQueue()
        for i in ['r','o','y','g','b','v']:            
            search.put((1, i))
        
        # print(search.queue)
        cnt = 0
        while not search.empty():
            cnt += 1
            n = search.get()
            mismatch = self.compare_instruction(n[1], target)
            if mismatch == -1:
                return n[0]
            elif mismatch <= n[0] - 1:
                continue
            else:
                for new_instr in self.add_instruction(n[1]):
                    search.put((n[0]+1, new_instr))

    def process_list(self):
        for barcode in self.barcodes:
            self.total += self.find_num(barcode)
            # print(self.total)      

if __name__ == "__main__":
    pt1 = Puzzle(day04input.input)
    pt1.process_list()
    print(pt1.total)

