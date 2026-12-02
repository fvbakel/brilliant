
import bisect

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
        self.big_threshold = 5
        self.current_index = 0
        self.removed:set[int] = set()
        self.removed_letters:list[str] = []

    def walk(self,instructions:list[int]):
        for nr,instruction in enumerate(instructions):
            self.move(instruction)
            self.pick_letter()

    def big_move(self,steps:int):
        if steps == 0:
            return
        sorted_index = sorted(self.removed)
        forward = True
        if steps < 0:
            forward = False

        if forward:
            lower = self.current_index
            upper = self.current_index + steps
        else:
            upper = self.current_index
            lower = self.current_index + steps

        lo = bisect.bisect_left(sorted_index, lower)
        hi = bisect.bisect_right(sorted_index, upper)

        nr_of_removed = len(sorted_index[lo:hi])
        self.current_index = self.current_index + steps
        if self.current_index in self.removed:
            nr_of_removed -=1
            while self.current_index in self.removed:
                if forward:
                    self.current_index +=1
                else:
                    self.current_index -=1
        if forward:
            self.move(nr_of_removed)
        else:
            self.move(-nr_of_removed)

    def move(self,steps:int):
        if steps == 0:
            return
        forward = True
        if steps < 0:
            forward = False

        abs_step = abs(steps)
        if abs_step > self.big_threshold:
            self.big_move(steps)
        else:
            for step in range(0,abs_step):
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
