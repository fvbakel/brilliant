class WordPass:

    def __init__(self,seed:str,start:int,lenght:int):
        self.seed   = seed
        self.start  = start
        self.lenght = lenght
        self.size_needed = self.start -1 + self.lenght
        self.pass_string:str = self.seed

    def make_pass_string(self):
        self.pass_string:str = self.seed
        step = 0
        while len(self.pass_string) < self.size_needed:
            step +=1
            begin = self.pass_string[step-1:step -1 +step]
            to_add = begin[::-1]
            self.pass_string += to_add

    def get_password(self):
        if len(self.pass_string) < self.size_needed:
            self.make_pass_string()
        return self.pass_string[self.start -1 :self.start -1 + self.lenght]

def solve_part_1():
    wordpass = WordPass('rdjqmwtp',1672,16)
    wordpass.make_pass_string()

    print(f"Password = {wordpass.get_password()}")

if __name__ == "__main__":
    solve_part_1()