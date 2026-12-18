import copy

class Microwave():

    def __init__(self):
        self.current_display = 0
        self.max_display = 4

    def set_current_display(self,new_value:int):
        if new_value >9999:
            return
        self.current_display = new_value

    def reset(self):
        self.current_display = 0

    def append(self,value:int):
        if self.current_display == 0:
            self.set_current_display(value)
        else:
            new_value = f"{self.current_display}{value}"
            self.set_current_display(int(new_value))

    def multiply(self,value:int):
        self.set_current_display(self.current_display * value)

    def devide(self,value:int):
        self.set_current_display(self.current_display // value)

    def replace(self,old:str|int,new:str|int):
        new_value = str(self.current_display).replace(str(old),str(new))
        self.set_current_display(int(new_value))

    def oct(self):
        oct_value = str(oct(self.current_display))
        self.set_current_display(int(oct_value[2:]))

    def bksp(self):
        str_value = str(self.current_display)
        new_value = str_value[:-1]
        if new_value == "":
            self.set_current_display(0)
        else:
            self.set_current_display(int(new_value))

    def press_button(self,button:str):
        button_text = button[1:-1]
        if button_text == "oct":
            self.oct()
            return
        if button_text == "bksp":
            self.bksp()
            return
        if button_text[0] == "*":
            self.multiply(int(button_text[1:]))
            return
        if button_text[0] == "/":
            self.devide(int(button_text[1:]))
            return
        if "->" in button_text:
            fields = button_text.split("->")
            self.replace(fields[0],fields[1])
            return
        self.append(int(button_text))
        

class BruteForceMicrowave():

    def __init__(self,available_buttons:list[str]=[]):
        self.available_buttons = available_buttons

        self.microwave = Microwave()
        self.reset()

    def reset(self):
        self.microwave.reset()
        self.numbers_reached:set[int] = set()
        self.new_numbers_reached:set[int] = set()
        self.current_number = 0
        self.numbers_reached.add(0)
        self.new_numbers_reached.add(0)

    def store_and_reset(self):
        if self.microwave.current_display not in self.numbers_reached:
            self.numbers_reached.add(self.microwave.current_display)
            self.new_numbers_reached.add(self.microwave.current_display)
        self.microwave.reset()
        self.microwave.set_current_display(self.current_number)

    def try_nr_of_presses(self,nr_of_presses:int):
        for i in range(0,nr_of_presses):
            numbers_so_far = self.new_numbers_reached
            self.new_numbers_reached = set()
            for num in numbers_so_far:
                self.current_number = num
                self.microwave.set_current_display(num)
                if len(self.available_buttons) == 0:
                    self.try_all_once()
                else:
                    self.try_all_buttons_once()

    def try_all_buttons_once(self):
        for button in self.available_buttons:
            self.microwave.press_button(button)
            self.store_and_reset()

    def try_all_once(self):
        for i in range(0,10):
            self.microwave.append(i)
            self.store_and_reset()

        for i in range(0,10):
            self.microwave.multiply(i)
            self.store_and_reset()

        for i in range(1,10):
            self.microwave.devide(i)
            self.store_and_reset()

        for i in range(0,10):
            for j in range(0,10):
                self.microwave.replace(i,j)
                self.store_and_reset()

        self.microwave.oct()
        self.store_and_reset()

        self.microwave.bksp()
        self.store_and_reset()

def try_all_buttons():
    brute = BruteForceMicrowave()
    brute.try_nr_of_presses(1)
    numbers_found = sorted(list(brute.numbers_reached))
    print(numbers_found)

    brute.reset()
    brute.try_nr_of_presses(2)
    numbers_found = sorted(list(brute.numbers_reached))
    print(numbers_found)

    brute.reset()
    brute.try_nr_of_presses(3)
    numbers_found = sorted(list(brute.numbers_reached))
    print(numbers_found)
    print(f"sum = {sum(numbers_found)}")


def solve_part_1():
    input = "[/2] [0->1] [1->9] [bksp] [*5] [2] [9] [*8] [oct]"
    available_buttons = input.split(" ")
    print(available_buttons)

    brute = BruteForceMicrowave(available_buttons=available_buttons) # pyright: ignore[reportArgumentType]
    brute.try_nr_of_presses(1)
    numbers_found = sorted(list(brute.numbers_reached))
    print(numbers_found)
    print(f"sum = {sum(numbers_found)}")

    brute.reset()
    brute.try_nr_of_presses(2)
    numbers_found = sorted(list(brute.numbers_reached))
    print(numbers_found)
    print(f"sum = {sum(numbers_found)}")

    brute.reset()
    brute.try_nr_of_presses(3)
    numbers_found = sorted(list(brute.numbers_reached))

    print(numbers_found)
    print(f"sum = {sum(numbers_found)}")

def solve_part_2_example():
    # part 2
    # example buttons: [9] [*9] [/2] [1->9] [oct] [bksp]
    # sum = 35332647
    input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    available_buttons = input.split(" ")
    print(available_buttons)

    brute = BruteForceMicrowave(available_buttons=available_buttons) # pyright: ignore[reportArgumentType]
    brute.try_nr_of_presses(20)
    numbers_found = sorted(list(brute.numbers_reached))
    print(numbers_found)
    print(f"sum = {sum(numbers_found)}")

def solve_part_2():
    input = "[/2] [0->1] [1->9] [bksp] [*5] [2] [9] [*8] [oct]"
    available_buttons = input.split(" ")
    print(available_buttons)

    brute = BruteForceMicrowave(available_buttons=available_buttons) # pyright: ignore[reportArgumentType]
    brute.try_nr_of_presses(999)
    new_numbers_found = sorted(list(brute.new_numbers_reached))
    print(new_numbers_found)
    print(f"sum = {sum(brute.numbers_reached)}")

if __name__ == "__main__":
    #try_all_buttons()
    solve_part_1()
    solve_part_2_example()

    solve_part_2()


    
