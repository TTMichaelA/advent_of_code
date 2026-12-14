import day05input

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

        if button_list == ['[9]', '[1->9]', '[oct]']:
            pass
        
        value = '0'
        for button in button_list:
            value = self.parse_button(button, value)

        if value == '133':
            pass
        self.numberset.add(int(value))


    def all_buttons(self):
        for button_list in self.combos:
            self.execute_buttons(button_list)

    def getsum(self):
        running_sum = 0
        for num in self.numberset:
            running_sum += num
        return running_sum

if __name__ == "__main__":
    pt1 = Puzzle(day05input.input)
    # print(pt1.buttons)
    # print(pt1.appender('[4]','234'))
    # print(pt1.multiplier('[*4]','234'))
    # print(pt1.divider('[/7]','118'))
    # print(pt1.exchanger('[1->8]','101'))
    # print(pt1.octalizer('173'))
    # print(pt1.backspace('173'))
    # print(pt1.backspace('0'))
    pt1.build_button_combos()
    print(len(pt1.combos))
    pt1.all_buttons()
    print(pt1.numberset)
    print(len(pt1.numberset))
    print(pt1.getsum())



