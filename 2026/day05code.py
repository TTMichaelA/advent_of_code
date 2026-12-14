import day05input
from queue import PriorityQueue

class Puzzle:

    def __init__(self, input):
        self.buttons = input.split()
        self.numberset = set()
        self.combos = []

    def parse_button(self, button, number):
        if '*' in button:
            return self.multiplier(button, number)    
        if '/' in button:
            return self.divider(button, number)
        if '>' in button:
            return self.exchanger(button, number)
        if button[1:4] == 'oct':
            return self.octalizer(number)
        if button[1:4] == 'bks':
            return self.backspace(number)
        if button[1].isnumeric():
            return self.appender(button, number)
        else:
            print("ERROR")
            return 0

    def appender(self, button, number):
        if number == '0':
            return button[1]
        return number + button[1]

    def multiplier(self, button, number):
        return str(int(number) * int(button[2]))

    def divider(self, button, number):
        return str(int(number) // int(button[2]))

    def exchanger(self, button, number):
        newnumber = ''
        for _ in number:
            if _ == button[1]:
                newnumber += button[4]
            else:
                newnumber += _
        return newnumber

    def octalizer(self, number):
        return str(oct(int(number)))[2:]

    def backspace(self, number):
        if number == '0':
            return number
        if len(number) == 1:
            return '0'
        return number[:len(number)-1]

    def build_button_combos(self):
        combos = []
        for button1 in self.buttons:
            combos.append([button1])

        for button1 in self.buttons:
            for button2 in self.buttons:
                combos.append([button1, button2])

        for button1 in self.buttons:
            for button2 in self.buttons:
                for button3 in self.buttons:
                    combos.append([button1, button2, button3])
        self.combos = combos

    def execute_buttons(self, button_list):
        
        value = '0'
        for button in button_list:
            value = self.parse_button(button, value)

        self.numberset.add(int(value))


    def all_buttons(self):
        for button_list in self.combos:
            self.execute_buttons(button_list)

    def getsum(self):
        running_sum = 0
        for num in self.numberset:
            running_sum += num
        return running_sum

    def search_space(self):
        visited = set()
        search = PriorityQueue()
        
        for button in self.buttons:
            search.put((1,(button,)))

        while not search.empty():
            next = search.get()
            if next in visited:
                continue
            visited.add(next)

            value = '0' 
            for button in next[1]:
                value = self.parse_button(button, value)
            if int(value) in self.numberset:
                continue
            if len(value) > 4:
                continue
            self.numberset.add(int(value))
            for button in self.buttons:
                search.put((next[0]+1, next[1] + (button,)))

        

if __name__ == "__main__":
    pt1 = Puzzle(day05input.input)
    pt1.build_button_combos()
    pt1.all_buttons()
    pt2 = Puzzle(day05input.input)
    print(pt2.search_space())
    print(pt2.getsum())



