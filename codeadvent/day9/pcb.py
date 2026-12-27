from enum import Enum

class TileType(Enum):
    OBSTRUCTION     = "#"
    DAMAGED         = "."
    VERTICAL        = "|"
    HORIZONTAL      = "-"
    RIGHT_DOWN      = "F"
    LEFT_DOWN       = "7"
    RIGHT_UP        = "L"
    LEFT_UP         = "J"

TIME_TABLE = {
    "|":2,
    "-":3,
    "F":5,
    "7":7,
    "L":11,
    "J":13
}

def get_position_factor(row:int,col:int):
    return (row + 1 ) + (col  * 1000)

class PCB:

    def __init__(self,input_file:str):
        self.input_file = input_file
        self.tiles:list[list[str]] =[]
        self._load()
        self.nr_of_rows = len(self.tiles)
        self.nr_of_cols = len(self.tiles[0])

    def _load(self):
        with open(self.input_file,"r") as input:
            for line in input:
                line = line.strip()
                row = list(line)
                self.tiles.append(row)

    def repair_damaged(self):
        while self.repair_cycle_once():
            pass

    def repair_cycle_once(self):
        progress = False
        for row_index,row in enumerate(self.tiles):
            for col_index,tile in enumerate(row):
                if tile == ".":
                    new_value = self.repair_cell(tile,row_index,col_index)
                    if new_value != '' and new_value != self.tiles[row_index][col_index]:
                        self.tiles[row_index][col_index] = new_value
                        progress = True
        return progress

    def repair_cell(self,tile:str,row_index:int,col_index:int):
        up_tile     = "#"
        down_tile   = "#"
        left_tile   = "#"
        right_tile  = "#"
        if row_index > 0:
            up_tile    = self.tiles[row_index-1][col_index]
        if row_index < self.nr_of_rows - 1:
            down_tile  = self.tiles[row_index+1][col_index]
        if col_index > 0:
            left_tile  = self.tiles[row_index][col_index-1]
        if col_index < self.nr_of_cols - 1:
            right_tile = self.tiles[row_index][col_index+1]

        # check known combinations
        LEFT_BLOCKED    = ("#","|","7","J")
        RIGHT_BLOCKED   = ('#',"|","L","F")
        UP_BLOCKED      = ("#","-","L","J")
        DOWN_BLOCKED    = ('#',"-","F","7")

        LEFT_CONNECT    = ("F","-","L")
        RIGHT_CONNECT   = ("7","-","J")
        UP_CONNECT      = ("F","|","7")
        DOWN_CONNECT    = ("L","|","J")

        # must be corner
        if left_tile in LEFT_BLOCKED and up_tile in UP_BLOCKED:
            return "F"
        if right_tile in RIGHT_BLOCKED and up_tile in UP_BLOCKED:
            return "7"
        if left_tile in LEFT_BLOCKED and down_tile  in DOWN_BLOCKED:
            return "L"
        if right_tile  in RIGHT_BLOCKED and down_tile in DOWN_BLOCKED:
            return "J"

        if left_tile in LEFT_CONNECT and down_tile in DOWN_CONNECT:
            return "7"
        if left_tile in LEFT_CONNECT and up_tile in UP_CONNECT:
            return "J"
        if right_tile in RIGHT_CONNECT and down_tile in DOWN_CONNECT:
            return "F"
        if right_tile in RIGHT_CONNECT and up_tile in UP_CONNECT:
            return "L"

        # must be straight
        if left_tile in LEFT_CONNECT and right_tile in RIGHT_CONNECT:
            return "-"
        if up_tile in UP_CONNECT and down_tile in DOWN_CONNECT:
            return "|"
        if left_tile in LEFT_BLOCKED and right_tile in RIGHT_BLOCKED: # 
            return "|"
        if up_tile in UP_BLOCKED and down_tile in DOWN_BLOCKED: # and (left_tile in LEFT_CONNECT or right_tile in RIGHT_CONNECT):
            return "-"

        return ""

    def calculate_print_time_in_microsec(self):
        time = 0
        for row_index,row in enumerate(self.tiles):
            for col_index,tile in enumerate(row):
                if tile != '.' and tile != '#':
                    time += TIME_TABLE[tile] * get_position_factor(row_index,col_index)
        return time


def solve_part_1():
    large_pcb = PCB("input.txt")
    large_pcb.repair_damaged()

    time = large_pcb.calculate_print_time_in_microsec()
    print(f"Time needed is {time} microseconds")

if __name__ == "__main__":
    solve_part_1()