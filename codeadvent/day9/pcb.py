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

    @classmethod
    def all(cls):
        return (Direction.UP,Direction.DOWN,Direction.LEFT,Direction.RIGHT)

    def oposite(self):
        if self == Direction.LEFT:
            return Direction.RIGHT
        if self == Direction.RIGHT:
            return Direction.LEFT
        if self == Direction.UP:
            return Direction.DOWN
        if self == Direction.DOWN:
            return Direction.UP
        return self


class TileType():

    def __init__(self,name:str,available_directions:set[Direction],damaged:bool = False):
        self.name = name
        self.damaged = damaged
        self.available_directions = available_directions
        self.blocked_directions = set(Direction.all()) - self.available_directions

    def can_connect_direction(self,direction:Direction):
        return direction in self.available_directions

    def can_connect(self):
        return len(self.available_directions) > 0

    
TILE_TYPES = {
    "#":TileType('#',set()),
    ".":TileType('.',set(Direction.all()),True),
    "|":TileType('|',{Direction.UP,Direction.DOWN}),
    "-":TileType('-',{Direction.LEFT,Direction.RIGHT}),
    "F":TileType('F',{Direction.DOWN,Direction.RIGHT}),
    "7":TileType('7',{Direction.DOWN,Direction.LEFT}),
    "L":TileType('L',{Direction.UP,Direction.RIGHT}),
    "J":TileType('J',{Direction.UP,Direction.LEFT}),
}

ALL_CONNECT_TYPES = set((
    TILE_TYPES["|"],
    TILE_TYPES["-"],
    TILE_TYPES["F"],
    TILE_TYPES["7"],
    TILE_TYPES["L"],
    TILE_TYPES["J"]

))


LEFT_BLOCKED_TYPE    = set((TILE_TYPES["#"],TILE_TYPES["|"],TILE_TYPES["7"],TILE_TYPES["J"]))
RIGHT_BLOCKED_TYPE   = set((TILE_TYPES["#"],TILE_TYPES["|"],TILE_TYPES["L"],TILE_TYPES["F"]))
UP_BLOCKED_TYPE      = set((TILE_TYPES["#"],TILE_TYPES["-"],TILE_TYPES["L"],TILE_TYPES["J"]))
DOWN_BLOCKED_TYPE    = set((TILE_TYPES['#'],TILE_TYPES["-"],TILE_TYPES["F"],TILE_TYPES["7"]))

LEFT_CONNECT_TYPE    = set((TILE_TYPES["F"],TILE_TYPES["-"],TILE_TYPES["L"]))
RIGHT_CONNECT_TYPE   = set((TILE_TYPES["7"],TILE_TYPES["-"],TILE_TYPES["J"]))
UP_CONNECT_TYPE      = set((TILE_TYPES["F"],TILE_TYPES["|"],TILE_TYPES["7"]))
DOWN_CONNECT_TYPE    = set((TILE_TYPES["L"],TILE_TYPES["|"],TILE_TYPES["J"]))

class Tile:

    def __init__(self,pcb:PCB,name:str,row_index:int,col_index:int):
        self.pcb = pcb
        self.org_name = name
        self.tile_type = TILE_TYPES[name]
        self.row_index = row_index
        self.col_index = col_index
        self.connected:dict[Direction,Tile] = dict()
        self.visited = False

        #damaged only
        # TODO, move to compisite sub class
        self.possible_types:set[TileType] =set()
        self.available_directions:set[Direction]
        self.must_have_directions:set[Direction]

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

    def get_tile_in_direction(self,direction:Direction):
        if direction == Direction.UP:
            if not self.has_up:
                raise(ValueError(f"Unexpected direction requested {direction}"))
            return self.up
        if direction == Direction.DOWN:
            if not self.has_down:
                raise(ValueError(f"Unexpected direction requested {direction}"))
            return self.down
        if direction == Direction.LEFT:
            if not self.has_left:
                raise(ValueError(f"Unexpected direction requested {direction}"))
            return self.left
        if direction == Direction.RIGHT:
            if not self.has_right:
                raise(ValueError(f"Unexpected direction requested {direction}"))
            return self.right

    def get_tile_type_in_direction(self,direction:Direction):
            if direction == Direction.UP:
                return self.up_type
            if direction == Direction.DOWN:
                return self.down_type
            if direction == Direction.LEFT:
                return self.left_type
            if direction == Direction.RIGHT:
                return self.right_type

    def set_tile_type(self, new_type:TileType):
        self.tile_type = new_type

    def update_connected(self):
        if self.tile_type.damaged:
            return
        for direction in self.tile_type.available_directions:
            connected_tile = self.get_tile_in_direction(direction)
            oposite_direction = direction.oposite()
            if connected_tile.tile_type.can_connect_direction(oposite_direction):
                self.connected[direction] = connected_tile
                connected_tile.connected[oposite_direction] = self

    def is_loop(self):
        self.visited = True
        start       = self
        is_loop     = False
        for child in self.connected.values():
            current     = self
            next        = child
            while next is not None:
                next.visited = True
                other_connected = set(next.connected.values())
                other_connected.remove(current)
                current = next
                if len(other_connected) == 1:
                    next = other_connected.pop()
                    if next == start:
                        is_loop = True
                        return is_loop
                elif len(other_connected) > 1:
                    raise(ValueError(f"Did not expect more than one connection after removal of current"))
                else:
                    next = None
        return is_loop

    def get_next_damaged(self):
        start       = self
        current     = self
        next        = None
        if len(self.connected) > 0:
            next = list(self.connected.values())[0]
        
        while next is not None:
            other_connected = set(next.connected.values())
            other_connected.remove(current)
            current = next
            if len(other_connected) == 1:
                next = other_connected.pop()
                if next == start:
                    # this is a loop
                    return None
            elif len(other_connected) > 1:
                raise(ValueError(f"Did not expect more than one connection after removal of current"))
            else:
                next = None

        # now current has atleast one connection that points to a damaged tile
        for direction in current.tile_type.available_directions:
            connected_tile = current.get_tile_in_direction(direction)
            if connected_tile.tile_type.damaged:
                return connected_tile
        raise(ValueError(f"Expected to find atleast one damaged tile"))

    def initial_fill_possible_types(self):
        if not self.tile_type.damaged:
            self.possible_types.add(self.tile_type)
            return
        self.available_directions = set(Direction.all())
        self.must_have_directions = set()
        self.update_available_directions()
        self.update_possible_types()

    def update_available_directions(self):
        if not self.tile_type.damaged:
            return
        for direction in self.tile_type.available_directions:
            if direction in self.available_directions:
                child_type = self.get_tile_type_in_direction(direction)
                if direction.oposite() not in child_type.available_directions:
                    self.available_directions.remove(direction)
                elif not child_type.damaged:
                    self.must_have_directions.add(direction)

    def update_possible_types(self):
        for tile_type in ALL_CONNECT_TYPES:
            if          self.available_directions.issuperset(tile_type.available_directions) \
                and     self.must_have_directions.issubset(tile_type.available_directions):
                    self.possible_types.add(tile_type)
            elif tile_type in self.possible_types:
                self.possible_types.remove(tile_type)

    def repair(self):
        if not self.tile_type.damaged:
            return
        self.update_available_directions()
        self.update_possible_types()
        if len(self.possible_types) == 1:
            self.set_tile_type(list(self.possible_types)[0])
            return True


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

    def repair_damaged_2(self):
        self.initial_fill_possible_types()
        while self.repair_cycle_once_2():
            pass

    def repair_cycle_once_2(self):
        progress = False
        for row_index,row in enumerate(self.tiles):
            for col_index,tile in enumerate(row):
                if tile.tile_type.damaged:
                    if tile.repair():
                        progress = True
        return progress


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
        if tile.left_type in LEFT_BLOCKED_TYPE and tile.up_type in UP_BLOCKED_TYPE:
            return TILE_TYPES["F"]
        if tile.right_type in RIGHT_BLOCKED_TYPE and tile.up_type in UP_BLOCKED_TYPE:
            return TILE_TYPES["7"]
        if tile.left_type in LEFT_BLOCKED_TYPE and tile.down_type  in DOWN_BLOCKED_TYPE:
            return TILE_TYPES["L"]
        if tile.right_type  in RIGHT_BLOCKED_TYPE and tile.down_type in DOWN_BLOCKED_TYPE:
            return TILE_TYPES["J"]

        if tile.left_type in LEFT_CONNECT_TYPE and tile.down_type in DOWN_CONNECT_TYPE:
            return TILE_TYPES["7"]
        if tile.left_type in LEFT_CONNECT_TYPE and tile.up_type in UP_CONNECT_TYPE:
            return TILE_TYPES["J"]
        if tile.right_type in RIGHT_CONNECT_TYPE and tile.down_type in DOWN_CONNECT_TYPE:
            return TILE_TYPES["F"]
        if tile.right_type in RIGHT_CONNECT_TYPE and tile.up_type in UP_CONNECT_TYPE:
            return TILE_TYPES["L"]

        # must be straight
        if tile.left_type in LEFT_CONNECT_TYPE and tile.right_type in RIGHT_CONNECT_TYPE:
            return TILE_TYPES["-"]
        if tile.up_type in UP_CONNECT_TYPE and tile.down_type in DOWN_CONNECT_TYPE:
            return TILE_TYPES["|"]
        if tile.left_type in LEFT_BLOCKED_TYPE and tile.right_type in RIGHT_BLOCKED_TYPE:
            return TILE_TYPES["|"]
        if tile.up_type in UP_BLOCKED_TYPE and tile.down_type in DOWN_BLOCKED_TYPE: 
            return TILE_TYPES["-"]

        return tile.tile_type

    def update_connected(self):
        for row in self.tiles:
            for tile in row:
                tile.update_connected()

    def calculate_print_time_in_microsec(self):
        time = 0
        for row_index,row in enumerate(self.tiles):
            for col_index,tile in enumerate(row):
                if tile.tile_type.name != '.' and tile.tile_type.name != '#':
                    time += TIME_TABLE[tile.tile_type.name] * get_position_factor(row_index,col_index)
        return time

    def get_next(self):
        for row in self.tiles:
            for tile in row:
                if not tile.visited and tile.tile_type.can_connect():
                    return tile
        return None

    def reset_visited(self):
        for row in self.tiles:
            for tile in row:
                tile.visited = False

    def check_if_single_loop(self):
        self.reset_visited()
        start_tile = self.get_next()
        if start_tile is None:
            raise(ValueError("Expected to find at least one connectable type"))
        loop_found = start_tile.is_loop()
        next_tile = self.get_next()
        if next_tile is None and loop_found:
            return LoopType.SINGLE_LOOP_ALL
        
        while next_tile is not None:
            loop_found = next_tile.is_loop()
            if loop_found:
                return LoopType.AT_LEAST_ONE_LOOP_NOT_ALL
            next_tile = self.get_next()
        
        return LoopType.NO_LOOP

    def initial_fill_possible_types(self):
        for row in self.tiles:
            for tile in row:
                tile.initial_fill_possible_types()

    def complete_loop(self):
        start_tile = self.get_next()
        if start_tile is None:
            raise(ValueError("Expected to find at least one connectable type"))
        next = start_tile.get_next_damaged()
        # TODO

class LoopType(Enum):
    NO_LOOP                     = 1
    SINGLE_LOOP_ALL             = 2
    AT_LEAST_ONE_LOOP_NOT_ALL   = 3

def solve_part_1():
    large_pcb = PCB("input.txt")
    large_pcb.repair_damaged()

    time = large_pcb.calculate_print_time_in_microsec()
    print(f"Time needed is {time} microseconds")

def solve_part_2():
    large_pcb = PCB("input.txt")
    large_pcb.repair_damaged()

    time = large_pcb.calculate_print_time_in_microsec()
    print(f"Time needed part 1 is {time} microseconds")

    large_pcb.update_connected()
    loop_type = large_pcb.check_if_single_loop() 
    print(f"Loop type is {loop_type}")
    if loop_type != LoopType.NO_LOOP:
        print(f"Error Loop type is {loop_type} expected no loop")

if __name__ == "__main__":
    #solve_part_1()
    solve_part_2()