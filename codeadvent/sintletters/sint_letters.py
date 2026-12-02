


def get_letter(global_index:int):
    return (chr(ord('A') + (global_index % 26)))

def instructions_from_file(filename):
    instructions:list[int] = []
    with open(filename,"r") as f:
        for line in f:
            instructions.append(int(line))
    return instructions

class Walker:

    def __init__(self):
        self.current_index = 0
        self.removed:set[int] = set()
        self.removed_letters:list[str] = []

    def walk(self,instructions:list[int]):
        for nr,instruction in enumerate(instructions):
            if (nr % 10) == 0:
                print(f"Processing instruction {nr}")
            self.move(instruction)
            self.pick_letter()

    def move(self,steps:int):
        if steps == 0:
            return
        forward = True
        if steps < 0:
            forward = False

        for step in range(0,abs(steps)):
            self.move_one(forward)

    def move_one(self,forward:bool):
        if forward:
            self.current_index +=1
        else:
            self.current_index -=1
        while self.current_index in self.removed:
            if forward:
                self.current_index +=1
            else:
                self.current_index -=1

    def pick_letter(self):
        if self.current_index in self.removed:
            raise ValueError(f"Can not remove a letter at index {self.current_index} that is already removed.")
        
        self.removed_letters.append(get_letter(self.current_index))
        self.removed.add(self.current_index)
        self.move_one(forward=True)

    def get_result(self):
        return "".join(self.removed_letters)
