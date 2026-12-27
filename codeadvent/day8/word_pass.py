OFFSET = 100_000_000_000_000

class WordPass:

    def __init__(self,seed:str,start:int,lenght:int):
        self.seed   = seed
        self.start  = start
        self.lenght = lenght
        self.size_needed = self.start -1 + self.lenght
        self.pass_string:str = self.seed
        self.step:int = 0

    def make_pass_string(self):
        self.pass_string:str = self.seed
        self.step = 0
        while len(self.pass_string) < self.size_needed:
            self.step +=1
            begin = self.pass_string[self.step-1:self.step -1 +self.step]
            to_add = begin[::-1]
            self.pass_string += to_add

    def get_password(self):
        if len(self.pass_string) < self.size_needed:
            self.make_pass_string()
        return self.pass_string[self.start -1 :self.start -1 + self.lenght]

class WordPassOffset:

    def __init__(self,seed:str,start:int,lenght:int,offset:int):
        self.seed   = seed
        self.start  = start
        self.lenght = lenght
        self.offset = offset

        self.actual_start = self.start + self.offset
        self.size_needed = self.actual_start -1 + self.lenght

        self.steps_needed:int = 0 
        self.step_starts_at:list[int] = []
        self._calculate_steps_needed()
        self.start_size_needed:int = 2 * self.steps_needed

        self.pass_string_start:str = self.seed

    def _calculate_steps_needed(self):
        size = len(self.seed)
        self.step_starts_at:list[int] = []
        step = 0
        while size < self.size_needed:
            self.step_starts_at.append(size)
            step += 1
            size += step
        self.steps_needed = step

    def make_pass_string_start(self):
        self.pass_string_start:str = self.seed
        step = 0
        while len(self.pass_string_start) < self.start_size_needed:
            step +=1
            begin = self.pass_string_start[step-1:step -1 +step]
            to_add = begin[::-1]
            self.pass_string_start += to_add

    def get_password(self):
        if self.actual_start > self.step_starts_at[-1]:
            # reverse password is in the pass_string_start
            diff = self.actual_start - self.step_starts_at[-1]
            print(f"diff={diff}")
            tail = self.pass_string_start[self.steps_needed-1:self.steps_needed-1 + self.steps_needed]
            reverse_tail = tail[::-1]
            return reverse_tail[diff-1:diff-1+self.lenght]
        else:
            # password is concatenation of end of pass_string_start + reverse of pass_string_start
            tail_previous = self.pass_string_start[self.steps_needed-2:self.steps_needed-2 + self.steps_needed-1]
            reverse_tail_previous = tail_previous[::-1]

            tail = self.pass_string_start[self.steps_needed-1:self.steps_needed-1 + self.steps_needed]
            reverse_tail = tail[::-1]

            diff = self.actual_start - self.step_starts_at[-1]
            pass_from_previous = reverse_tail_previous[diff-1:]
            print(pass_from_previous)
            needed = self.lenght - len(pass_from_previous)
            pass_from_tail = reverse_tail[:needed]
            return f"{pass_from_previous}{pass_from_tail}"


def analyze_no_offset():
    print(f"seed_size|size_needed|start|lenght|step|found_at_index|reverse found")
    for seed_size in range(2,9):
        do_all(seed_size)

def do_all(seed_size):
    letters = 'abcdefghi'
    min_start = 1000
    max_start = 1100
    max_lenght = 8
    wordpass = WordPass(letters[0:seed_size],max_start,max_lenght)
    wordpass.make_pass_string()

    for start in range(min_start,max_start+1):
        for lenght in range(3,max_lenght+1):
            wordpass.lenght = lenght
            wordpass.start = start
            wordpass.get_password()
            password = wordpass.get_password()
            reverse_password = password[::-1]
            found_at_index = -1
            if reverse_password in wordpass.pass_string:
                found_at_index = wordpass.pass_string.index(reverse_password)
            print(f"{seed_size}|{wordpass.size_needed}|{start}|{lenght}|{wordpass.step}|{found_at_index}|{found_at_index != -1}")


def solve_part_1():
    print("Solving part 1")
    wordpass = WordPass('rdjqmwtp',1672,16)
    wordpass.make_pass_string()
    password = wordpass.get_password()
    reverse_password = password[::-1]
    found_at_index = wordpass.pass_string.index(reverse_password)
    print(f"Reverse password = {reverse_password} found at index {found_at_index}")
    print(f"Password = {password}")

    print("Solving part 1 with offset 0")
    wordpass = WordPassOffset('rdjqmwtp',1672,16,0)
    print(f"Steps start at: {wordpass.step_starts_at}")
    print(f"Actual start at: {wordpass.actual_start}")
    wordpass.make_pass_string_start()
    found_at_index = wordpass.pass_string_start.index(reverse_password)
    print(f"Reverse password = {reverse_password} found at index {found_at_index}")
    if password in wordpass.pass_string_start:
        found_at_index = wordpass.pass_string_start.index(password)
        print(f"Password = {password} found at index {found_at_index}")
    print(f"Lenght: {wordpass.lenght}")
    print(f"Total pass string size needed: {wordpass.size_needed}")
    print(f"Nr of steps needed: {wordpass.steps_needed}")
    print(f"Start size needed: {wordpass.start_size_needed}")
    print(f"Start size generated: {len(wordpass.pass_string_start)}")
    password_2 = wordpass.get_password()
    print(f"password_2 = {password_2}")


def solve_part_2():
    print("Solving part 2")
    wordpass = WordPassOffset('rdjqmwtp',1672,16,OFFSET)
    # 100_000_000_001_687, this would be 100 terabytes!
    print(f"Total pass string size needed: {wordpass.size_needed}")
    print(f"Nr of steps needed: {wordpass.steps_needed}")
    # 28284272 is 28 Mb, that should be possible!
    print(f"Start size needed: {wordpass.start_size_needed}")
    wordpass.make_pass_string_start()
    wordpass.get_password()
    password = wordpass.get_password()
    print(f"Password = {password}")

if __name__ == "__main__":
    solve_part_1()
    solve_part_2()
    #analyze_no_offset()