
import re

class FixBarcode():
    
    def __init__(self,patern:str):
        self.patern = patern
        
        self.colors = "roygbv"
        self.size = len(patern)
        self.distinct_letters:set[str] = set()
        self.nr_of_letters = 0
        self.nr_of_unknown = 0
        for char in self.patern:
            if char == "?":
                self.nr_of_unknown += 1
            else:
                self.nr_of_letters += 1
                self.distinct_letters.add(char)

        self.instruction = ""

    def get_min_instruction_size(self):
        return len(self.instruction)

    def is_solved(self):
        return self.instruction != ""

    def verify_instruction(self,instruction:str = ""):
        if instruction == "":
            return False
        
        full_instruction = self.make_full_instruction(instruction)
        re_patern = self.patern.replace("?",".")
        result = re.match(re_patern,full_instruction)
        return result is not None

    def make_full_instruction(self, instruction):
        if instruction == "":
            raise(ValueError("Instruction can not be empty for making full instruction"))
        
        full_instruction = ""
        while len(full_instruction) < self.size:
            full_instruction += instruction

        full_instruction = full_instruction[0:self.size]
        return full_instruction

    def verify_current_instruction(self):
        if not self.is_solved():
            return False
        return self.verify_instruction(self.instruction)

    def calculate_minimal_instruction(self):
        if self.nr_of_unknown == 0 and self.nr_of_letters == len(self.distinct_letters):
            self.instruction = self.patern
            return
        if self.nr_of_letters == 0:
            self.instruction = self.colors[0]
            return
        if len(self.distinct_letters) == 1:
            self.instruction = list(self.distinct_letters)[0]
            return
        generator = CombinationGenerator(self.distinct_letters)
        size = generator.current_size
        while size <= len(self.patern):
            for combination in generator.combinations[size]:
                if self.verify_instruction(combination):
                    self.instruction = combination
                    return
            generator.make_next_combinations()
            size +=1

class CombinationGenerator():

    def __init__(self,distinct_letters:set[str]):
        self.distinct_letters = distinct_letters
        self.letters = "".join(self.distinct_letters)
        self.combinations:list[list[str]] = []
        self.current_size = 0
        self.combinations.append([""])
        self._make_initial_combinations()

    def make_next_combinations(self):
        self.combinations.append([])
        for combination in self.combinations[self.current_size]:
            self.combinations[self.current_size + 1].extend(self.get_derived_combinations(combination))
        self.current_size += 1


    def _make_initial_combinations(self):
        while self.current_size < len(self.letters):
            self.make_next_combinations()

    def get_derived_combinations(self,pre_fix:str):
        extra = []
        for letter in self.letters:
            extra.append(f"{pre_fix}{letter}")
        return extra



def process_input_file():
    all_solved = True
    sum_of_instructions = 0
    nr_solved = 0
    total = 0
    with open("input.txt","r") as input:
        with open("output_part_1.txt","w") as output:
            header_line = "input,is_solved,is_valid,min_instruction_size"
            header_line += ",size"
            header_line += ",nr_of_letters"
            header_line += ",nr_of_unknown"
            header_line += ",nr_of_distinct_letters"
            header_line += ",instruction"
            header_line += ",full_instruction"
            output.write(f"{header_line}\n")
            for line in input:
                total +=1
                clean_line = line.strip()
                barcode = FixBarcode(clean_line)
                barcode.calculate_minimal_instruction()
                output_line = f"{clean_line},{barcode.is_solved()},{barcode.verify_current_instruction()},{barcode.get_min_instruction_size()}"
                output_line +=f",{barcode.size}"
                output_line += f",{barcode.nr_of_letters}"
                output_line += f",{barcode.nr_of_unknown}"
                output_line += f",{len(barcode.distinct_letters)}"
                output_line += f",{barcode.instruction}"
                full_instruction = ""
                if barcode.is_solved():
                    full_instruction = barcode.make_full_instruction(barcode.instruction)
                    sum_of_instructions += barcode.get_min_instruction_size()
                    nr_solved += 1
                else:
                    all_solved = False
                output_line += f",{full_instruction}"

                output.write(f"{output_line}\n")

    print(f"Solved {nr_solved} out of {total}")
    if all_solved:
        print(f"All input was solved, the minmal sum of instructions is {sum_of_instructions}")
    else:
        print("Not all input was solved please check output_part_1.txt")

if __name__ == "__main__":
    process_input_file()