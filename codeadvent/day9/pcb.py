from enum import Enum

class ExtendedEnum(Enum):

    @classmethod
    def list(cls):
        return list(map(lambda c: c.value, cls))

class Direction(ExtendedEnum):
    UP      = 'UP'
    DOWN    = 'DOWN'
    LEFT    = 'LEFT'
    RIGHT   = 'RIGHT'

class TileType():

    def __init__(self,name:str,available_directions:set[Direction],damaged:bool = False):
        self.name = name
        self.damaged = damaged
        self.available_directions = available_directions
        self.blocked_directions = set(Direction.list()) - self.available_directions

TILE_TYPES = {
    "#":TileType('#',set()),
    ".":TileType('.',set(),True),
    "|":TileType('|',{Direction.UP,Direction.DOWN}),
    "-":TileType('-',{Direction.LEFT,Direction.RIGHT}),
    "F":TileType('F',{Direction.DOWN,Direction.RIGHT}),
    "7":TileType('7',{Direction.DOWN,Direction.LEFT}),
    "L":TileType('L',{Direction.UP,Direction.RIGHT}),
    "J":TileType('J',{Direction.UP,Direction.LEFT}),
}

LEFT_BLOCKED    = ("#","|","7","J")
RIGHT_BLOCKED   = ('#',"|","L","F")
UP_BLOCKED      = ("#","-","L","J")
DOWN_BLOCKED    = ('#',"-","F","7")

LEFT_CONNECT    = ("F","-","L")
RIGHT_CONNECT   = ("7","-","J")
UP_CONNECT      = ("F","|","7")
DOWN_CONNECT    = ("L","|","J")

class Tile:

    def __init__(self,pcb:PCB,name:str,row_index:int,col_index:int):
        self.pcb = pcb
        self.org_name = name
        self.tile_type = TILE_TYPES[name]
        self.row_index = row_index
        self.col_index = col_index
        self.connected:dict[Direction,Tile] = dict()
        self.visited = False

    @property
    def has_up(self):
        return self.row_index > 0
    
    @property
    def up(self):
        return self.pcb.tiles[self.row_index-1][self.col_index]

    @property
    def up_type(self):
        if self.has_up:
            return self.up.tile_type
        else:
            return TILE_TYPES['#']

    @property
    def has_down(self):
        return self.row_index < (self.pcb.nr_of_rows -1)
    
    @property
    def down(self):
        return self.pcb.tiles[self.row_index+1][self.col_index]

    @property
    def down_type(self):
        if self.has_down:
            return self.down.tile_type
        else:
            return TILE_TYPES['#']

    @property
    def has_left(self):
        return self.col_index > 0

    @property
    def left(self):
        return self.pcb.tiles[self.row_index][self.col_index -1]

    @property
    def left_type(self):
        if self.has_left:
            return self.left.tile_type
        else:
            return TILE_TYPES['#']

    @property
    def has_right(self):
        return self.col_index < (self.pcb.nr_of_cols -1)

    @property
    def right(self):
        return self.pcb.tiles[self.row_index][self.col_index +1]

    @property
    def right_type(self):
        if self.has_right:
            return self.right.tile_type
        else:
            return TILE_TYPES['#']

    def set_tile_type(self, new_type:TileType):
        self.tile_type = new_type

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
        self.tiles:list[list[Tile]] =[]
        self._load()
        self.nr_of_rows = len(self.tiles)
        self.nr_of_cols = len(self.tiles[0])

    def _load(self):
        with open(self.input_file,"r") as input:
            for row_index,line in enumerate(input):
                line = line.strip()
                self.tiles.append([])
                for col_index,tile_name in enumerate(line):
                    self.tiles[row_index].append(Tile(self,tile_name,row_index,col_index))

    def repair_damaged(self):
        while self.repair_cycle_once():
            pass

    def repair_cycle_once(self):
        progress = False
        for row_index,row in enumerate(self.tiles):
            for col_index,tile in enumerate(row):
                if tile.tile_type.name == ".":
                    new_type = self.repair_cell(tile)
                    if new_type != tile.tile_type:
                        tile.set_tile_type(new_type)
                        progress = True
        return progress

    def repair_cell(self,tile:Tile):
        # must be corner
        if tile.left_type.name in LEFT_BLOCKED and tile.up_type.name in UP_BLOCKED:
            return TILE_TYPES["F"]
        if tile.right_type.name in RIGHT_BLOCKED and tile.up_type.name in UP_BLOCKED:
            return TILE_TYPES["7"]
        if tile.left_type.name in LEFT_BLOCKED and tile.down_type.name  in DOWN_BLOCKED:
            return TILE_TYPES["L"]
        if tile.right_type.name  in RIGHT_BLOCKED and tile.down_type.name in DOWN_BLOCKED:
            return TILE_TYPES["J"]

        if tile.left_type.name in LEFT_CONNECT and tile.down_type.name in DOWN_CONNECT:
            return TILE_TYPES["7"]
        if tile.left_type.name in LEFT_CONNECT and tile.up_type.name in UP_CONNECT:
            return TILE_TYPES["J"]
        if tile.right_type.name in RIGHT_CONNECT and tile.down_type.name in DOWN_CONNECT:
            return TILE_TYPES["F"]
        if tile.right_type.name in RIGHT_CONNECT and tile.up_type.name in UP_CONNECT:
            return TILE_TYPES["L"]

        # must be straight
        if tile.left_type.name in LEFT_CONNECT and tile.right_type.name in RIGHT_CONNECT:
            return TILE_TYPES["-"]
        if tile.up_type.name in UP_CONNECT and tile.down_type.name in DOWN_CONNECT:
            return TILE_TYPES["|"]
        if tile.left_type.name in LEFT_BLOCKED and tile.right_type.name in RIGHT_BLOCKED:
            return TILE_TYPES["|"]
        if tile.up_type.name in UP_BLOCKED and tile.down_type.name in DOWN_BLOCKED: 
            return TILE_TYPES["-"]

        return tile.tile_type

    def calculate_print_time_in_microsec(self):
        time = 0
        for row_index,row in enumerate(self.tiles):
            for col_index,tile in enumerate(row):
                if tile.tile_type.name != '.' and tile.tile_type.name != '#':
                    time += TIME_TABLE[tile.tile_type.name] * get_position_factor(row_index,col_index)
        return time


def solve_part_1():
    large_pcb = PCB("input.txt")
    large_pcb.repair_damaged()

    time = large_pcb.calculate_print_time_in_microsec()
    print(f"Time needed is {time} microseconds")

if __name__ == "__main__":
    solve_part_1()