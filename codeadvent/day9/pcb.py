from enum import Enum
import sys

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

    def __init__(self,name:str,available_directions:set[Direction],line_char:str = "",damaged:bool = False):
        self.name = name
        self.line_char   = self.name
        if line_char != "":
            self.line_char = line_char
        self.damaged = damaged
        self.available_directions = available_directions
        self.blocked_directions = set(Direction.all()) - self.available_directions

    def can_connect_direction(self,direction:Direction):
        return (not self.damaged and direction in self.available_directions)

    def can_connect(self):
        return (not self.damaged and len(self.available_directions) > 0)

    def __str__(self):
        return self.line_char

    
TILE_TYPES = {
    "#":TileType('#',set()),
    ".":TileType('.',set(Direction.all()),damaged=True),
    "|":TileType('|',{Direction.UP,Direction.DOWN}, line_char='│'),
    "-":TileType('-',{Direction.LEFT,Direction.RIGHT}, line_char='─'),
    "F":TileType('F',{Direction.DOWN,Direction.RIGHT}, line_char='┌'),
    "7":TileType('7',{Direction.DOWN,Direction.LEFT}, line_char='┐'),
    "L":TileType('L',{Direction.UP,Direction.RIGHT}, line_char='└'),
    "J":TileType('J',{Direction.UP,Direction.LEFT}, line_char='┘')
}

LINE_CHAR_TYPES:dict[str,TileType] = dict()
for tile_type in TILE_TYPES.values():
    LINE_CHAR_TYPES[tile_type.line_char] = tile_type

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
        if name in TILE_TYPES:
            self.tile_type = TILE_TYPES[name]
        else:
            self.tile_type = LINE_CHAR_TYPES[name]
        self.row_index = row_index
        self.col_index = col_index
        self.connected:dict[Direction,Tile] = dict()
        self.visited = False
        self.frozen  = False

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
            for direction,child in self.connected.items():
                if direction.oposite() in child.connected:
                    child.connected.pop(direction.oposite())
            self.connected.clear()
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

        if self.tile_type.damaged or len(self.connected) == 0:
            raise(ValueError(f"Can not get a next damaged tile for a damaged tile"))
        if len(self.connected) == 1:
            # current has atleast one damaged cell connected
            pass
        elif len(self.connected) == 2:
            next = list(self.connected.values())[0]
        else:
            raise(ValueError(f"More than 2 connected cells should never be possible"))
        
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

    def initial_fill_possible_types_debug(self):
            print("in initial_fill_possible_types_debug")
            if not self.tile_type.damaged:
                self.possible_types.add(self.tile_type)
                return
            self.available_directions = set(Direction.all())
            self.must_have_directions = set()
            self.update_available_directions_debug()
            self.update_possible_types_debug()

    def update_available_directions_debug(self):
        if not self.tile_type.damaged:
            return
        for direction in self.tile_type.available_directions:
            if direction in self.available_directions:
                child_type = self.get_tile_type_in_direction(direction)
                if direction.oposite() not in child_type.available_directions:
                    print(f'removing direction {direction} from available, child_type = {child_type.name}')
                    self.available_directions.remove(direction)
                elif not child_type.damaged:
                    print(f'Adding direction {direction} to must_have_directions, child_type = {child_type.name}')
                    self.must_have_directions.add(direction)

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

    def update_possible_types_debug(self):
        for tile_type in ALL_CONNECT_TYPES:
            print(f'checking {tile_type.name}')
            if          self.available_directions.issuperset(tile_type.available_directions) \
                and     self.must_have_directions.issubset(tile_type.available_directions):
                    print(f'Adding  {tile_type.name}')
                    self.possible_types.add(tile_type)
            elif tile_type in self.possible_types:
                print(f'removing  {tile_type.name}')
                self.possible_types.remove(tile_type)


    def repair(self):
        if not self.tile_type.damaged:
            return
        self.update_available_directions()
        self.update_possible_types()
        if len(self.possible_types) == 1:
            self.set_tile_type(list(self.possible_types)[0])
            return True

    def get_id(self):
        return f"{self.row_index}-{self.col_index}"

    def __str__(self):
        return self.get_id()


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
        self.patches:list[Patch] = []
        #self.chains:dict[str,OpenChain] = dict() not sure if needed
        self.damaged_tile_vs_chain:dict[str,OpenChain] = dict()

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
        if next_tile is not None and loop_found:
            print(f"Loop at {start_tile.col_index} - {start_tile.row_index}")
            return LoopType.AT_LEAST_ONE_LOOP_NOT_ALL
        
        while next_tile is not None:
            loop_found = next_tile.is_loop()
            if loop_found:
                print(f"Loop at {next_tile.col_index} - {next_tile.row_index}")
                return LoopType.AT_LEAST_ONE_LOOP_NOT_ALL
            next_tile = self.get_next()
        
        return LoopType.NO_LOOP

    def get_nr_of_chains(self):
        self.update_connected()
        self.reset_visited()
        next_tile = self.get_next()
        if next_tile is None:
            raise(ValueError("Expected to find at least one connectable type"))
        nr = 0
        while next_tile is not None:
            next_tile.is_loop()
            next_tile = self.get_next()
            nr +=1
        return nr

    def initial_fill_possible_types(self):
        for row in self.tiles:
            for tile in row:
                tile.initial_fill_possible_types()

    def set_non_damaged_to_frozen(self):
        for row in self.tiles:
            for tile in row:
                if not tile.frozen and not tile.tile_type.damaged:
                    tile.frozen = True

    def solve(self):
        self.repair_damaged_2()
        self.set_non_damaged_to_frozen()
        self.update_connected()
        self.reset_visited()

        start_tile = self.get_next()
        if start_tile is None:
            raise(ValueError("Expected to find at least one connectable type"))
        next = start_tile.get_next_damaged()
        if next is None:
            return True
        self.nr_attempts = 0
        return self.solve_next(next)

    def solve_patch_based(self):
        self.repair_damaged_2()

        self.reset_patches()
        for patch in self.patches:
            if patch.solve_split():
                print(f"Applied split for patch {patch.id}")

        for max_outer_chains in [2,4]:
            for limit in [4,6,8,12,16,0]:
                if self.is_solved():
                    return True
                print(f"Solving patches with max {limit} tiles and max {max_outer_chains} outer chains")
                while self.solve_patch_based_one_cycle(limit,max_outer_chains):
                    dump_stats(self)
                    pass

            solved = self.is_solved()
            if not solved:
                print(f"Not solved after patch based solves with and max {max_outer_chains} outer chains")
                dump_pcb(self,line_nums=False,line_chars=True)
                dump_stats(self)
        
        solved = self.is_solved()
        if not solved:
            print("Not solved after patch based solves. Falling back to brute force")
            dump_pcb(self,line_nums=False,line_chars=True)
            dump_stats(self)
            solved = self.solve()

        return solved

    def solve_patch_based_one_cycle(self,limit_size:int=0,max_outer_chains:int=2):
        self.reset_patches()
        progress = False
        for patch in self.patches:
            if limit_size == 0 or len(patch.tiles_map) <= limit_size:
                if self.solve_one_patch(patch,max_outer_chains):
                    print(f"Solved patch {patch.id}")
                    progress = True
        return progress

    def solve_one_patch(self,patch:Patch,max_outer_chains:int=2):
        if patch.nr_of_outer_chains > max_outer_chains:
            return False
        
        next = patch.get_next_damaged()
        if next is None:
            return True
        self.nr_attempts = 0
        return self.solve_next(next,patch)

    def solve_next(self,next:Tile,patch:Patch|None = None):
        self.nr_attempts +=1
        if (self.nr_attempts % 1000) == 0:
            patch_info = ""
            if patch is not None:
                patch_info = f"patch: {patch.id} "
            print(f"Try to solve {patch_info}col {next.col_index} row {next.row_index} in attempt {self.nr_attempts}")
            sys.stdout.flush()
        next.initial_fill_possible_types()
        if next.repair():
            next.update_connected()
        for tyle_type in next.possible_types:
            next.set_tile_type(tyle_type)
            next.update_connected()
            
            loop_type = LoopType.NO_LOOP
            self.reset_visited()
            if next.is_loop():
                next_tile = self.get_next()
                if next_tile is None:
                    loop_type =  LoopType.SINGLE_LOOP_ALL
                if next_tile is not None:
                    loop_type = LoopType.AT_LEAST_ONE_LOOP_NOT_ALL
            if  loop_type == LoopType.SINGLE_LOOP_ALL:
                return True
            elif loop_type == LoopType.AT_LEAST_ONE_LOOP_NOT_ALL:
                # this tile type is causing the loop
                next.set_tile_type(TILE_TYPES['.'])
                next.update_connected()
                next.initial_fill_possible_types()
            else:
                # solution is still possible
                if patch is None:
                    new_next = next.get_next_damaged()
                else:
                    new_next = patch.get_next_damaged()
                if new_next is None:
                    # should not happen, but is solved
                    return True
                if self.solve_next(new_next,patch):
                    return True
                else:
                    next.set_tile_type(TILE_TYPES['.'])
                    next.update_connected()
                    next.initial_fill_possible_types()
        return False

    def reset_patches(self):
        self.patches:list[Patch] = []
        self.damaged_tile_vs_chain = dict()
        self.reset_visited()
        self.initial_fill_possible_types()
        self.update_connected()
        for row in self.tiles:
            for tile in row:
                if tile.tile_type.damaged and not tile.visited:
                    new_patch = Patch(self,tile)
                    self.patches.append(new_patch)

    def is_solved(self):
        self.update_connected()
        if self.check_if_single_loop() == LoopType.SINGLE_LOOP_ALL:
            return True

class ChainType(Enum):
    UNDEFINED   = "Undefined"
    INNER       = "Inner"
    OUTER       = "Outer"

class OpenChain():

    def __init__(self,start_damaged_tile:Tile,start_tile:Tile,start_patch:Patch):
        self.start_damaged_tile = start_damaged_tile
        self.start_tile = start_tile

        self.tiles:list[Tile] = []
        self.damaged_tiles:list[Tile] = []
        self.damaged_tiles.append(self.start_damaged_tile)
        self.start_patch = start_patch
        self._fill_tiles()
        self.chain_type:ChainType = ChainType.UNDEFINED
        self.id = ""
        self._make_id()

    def _fill_tiles(self):
        self.tiles.append(self.start_tile)
        current = self.start_tile
        next    = None
        if len(self.start_tile.connected.values()) == 1:
            next        = list(self.start_tile.connected.values())[0]
        while next is not None:
            self.tiles.append(next)
            other_connected = set(next.connected.values())
            other_connected.remove(current)
            current = next
            if len(other_connected) == 1:
                next = other_connected.pop()
            else:
                next = None

        for direction in current.tile_type.available_directions:
            neighbour_tile = current.get_tile_in_direction(direction)
            if neighbour_tile.tile_type.damaged and neighbour_tile != self.start_damaged_tile:
                self.damaged_tiles.append(neighbour_tile)

    def _make_id(self):
        size = len(self.tiles)
        if len(self.damaged_tiles) == 2:
            if self.damaged_tiles[0].get_id() < self.damaged_tiles[1].get_id():
                self.id = f"{self.damaged_tiles[0]}<-{size}->{self.damaged_tiles[1]}"
            else:
                self.id = f"{self.damaged_tiles[1]}<-{size}->{self.damaged_tiles[0]}"
        else:
            self.id = f"{self.start_damaged_tile}<-{size}->UNDEFINED"

class Patch():

    def __init__(self,pcb:PCB,start_tile:Tile):
        self.pcb = pcb
        self.start_tile = start_tile
        self.id = start_tile.get_id()
        self.tiles_map:dict[str,Tile] = dict()

        self.chains:dict[str,OpenChain] = dict()
        self.nr_of_inner_chains = 0
        self.nr_of_outer_chains = 0

        self._add_damaged_tiles()
        self._init_chains()
        self._chain_counts()
        

    def _add_damaged_tiles(self):
        if not self.start_tile.tile_type.damaged:
            raise(ValueError(f"Tile {self.start_tile.get_id()} is not damaged"))
        to_do:list[Tile] = []
        to_do.append(self.start_tile)
        while len(to_do) > 0:
            current = to_do.pop()
            self.tiles_map[current.get_id()] = current
            current.visited = True

            if current.has_up:
                if current.up.tile_type.damaged and not current.up.visited:
                    to_do.append(current.up)
            if current.has_down:
                if current.down.tile_type.damaged and not current.down.visited:
                    to_do.append(current.down)
            if current.has_left:
                if current.left.tile_type.damaged and not current.left.visited:
                    to_do.append(current.left)
            if current.has_right:
                if current.right.tile_type.damaged and not current.right.visited:
                    to_do.append(current.right)

    def _init_chains(self):
        for tile in self.tiles_map.values():
            
            if tile.get_id() in self.pcb.damaged_tile_vs_chain:
                existing_chain = self.pcb.damaged_tile_vs_chain[tile.get_id()]
                self.chains[existing_chain.id] = existing_chain
                continue

            new_chain = None
            if tile.up_type.can_connect_direction(Direction.DOWN):
                new_chain = OpenChain(tile,tile.up,self)
            if tile.down_type.can_connect_direction(Direction.UP):
                new_chain = OpenChain(tile,tile.down,self)
            if tile.left_type.can_connect_direction(Direction.RIGHT):
                new_chain = OpenChain(tile,tile.left,self)
            if tile.right_type.can_connect_direction(Direction.LEFT):
                new_chain = OpenChain(tile,tile.right,self)
            if new_chain is not None:
                self.chains[new_chain.id] = new_chain
                self.pcb.damaged_tile_vs_chain[tile.get_id()] = new_chain
                if len(new_chain.damaged_tiles) == 2:
                    self.pcb.damaged_tile_vs_chain[new_chain.damaged_tiles[1].get_id()] = new_chain
                    if new_chain.damaged_tiles[1].get_id() in self.tiles_map:
                        new_chain.chain_type = ChainType.INNER
                    else:
                        new_chain.chain_type = ChainType.OUTER
                else:
                    print(f"Warning only one or more than 2 damaged tile in chain {new_chain.id}")

    def _chain_counts(self):
        for chain in self.chains.values():
            if chain.chain_type == ChainType.INNER:
                self.nr_of_inner_chains +=1
            elif chain.chain_type == ChainType.OUTER:
                self.nr_of_outer_chains +=1

    def get_next_damaged(self):
        """
        Could be further optimized, now just naive implementation
        """
        for tile in self.tiles_map.values():
            if tile.tile_type.damaged:
                return tile
        return None

    def solve_split(self):
        row_count_map:dict[int,int] = dict()
        for tile in self.tiles_map.values():
            if tile.row_index not in row_count_map:
                row_count_map[tile.row_index] = 0
            row_count_map[tile.row_index] += 1

        rows = sorted(row_count_map.keys())

        split_row = 0
        for row in rows:
            if row_count_map[row] == 1:
                split_row=row
                break

        if split_row == 0:
            return False

        # split the patch in two sets. 
        above_tiles:set[Tile] = set()
        below_tiles:set[Tile] = set()
        split_tile:Tile|None = None
        for tile in self.tiles_map.values():
            if tile.row_index < split_row:
                above_tiles.add(tile)
            elif tile.row_index > split_row:
                below_tiles.add(tile)
            else:
                split_tile = tile
        
        if split_tile is None:
            return False

        nr_of_outer_above = 0
        for chain in self.chains.values():
            if chain.chain_type == ChainType.OUTER:
                if  chain.damaged_tiles[0] in above_tiles or \
                    chain.damaged_tiles[1] in above_tiles:
                        nr_of_outer_above += 1
            if chain.chain_type == ChainType.INNER:
                if  chain.damaged_tiles[0] in above_tiles and \
                    chain.damaged_tiles[1] not in above_tiles:
                        return False
                if  chain.damaged_tiles[1] in above_tiles and \
                    chain.damaged_tiles[0] not in above_tiles:
                        return False

        if nr_of_outer_above == 2:
            # split_tile belongs to the lower part
            if len(split_tile.possible_types) != 2:
                return False
            for tile_type in split_tile.possible_types:
                if Direction.DOWN in tile_type.available_directions:
                    split_tile.set_tile_type(tile_type)
                    split_tile.update_connected()
                    return True
        return False








class LoopType(Enum):
    NO_LOOP                     = 1
    SINGLE_LOOP_ALL             = 2
    AT_LEAST_ONE_LOOP_NOT_ALL   = 3

def dump_pcb(input_pcb:PCB,line_nums:bool =True,line_chars:bool=False):
    if line_nums:
        print("  :  0123456789")
    for row_index,row in enumerate(input_pcb.tiles):
        line = ''
        for tile in row:
            if line_chars:
                line += tile.tile_type.line_char
            else:
                line += tile.tile_type.name
        if line_nums:
            print(f"{row_index:2d} : {line}")
        else:
            print(f"{line}")

def dump_stats(input_pcb:PCB,patch_details:bool = False,include_chain_details:bool = False):
    print(f"Nr of rows          : {input_pcb.nr_of_rows}")
    print(f"Nr of cols          : {input_pcb.nr_of_cols}")
    print(f"Nr of patches found : {len(input_pcb.patches)}")
    print(f"Nr of chains found  : {len(input_pcb.damaged_tile_vs_chain)/2}")

    if not patch_details:
        return
    
    for patch in input_pcb.patches:
        print(f"  patch id           : {patch.id}")
        print(f"  nr of chains       : {len(patch.chains)}")
        print(f"  nr of outer chains : {patch.nr_of_outer_chains}")
        print(f"  nr of inner chains : {patch.nr_of_inner_chains}")
        if not include_chain_details:
            return
        for chain in patch.chains.values():
            print(f"    chain: {chain.id} is of type {chain.chain_type.value}")

def solve_part_1():
    large_pcb = PCB("input.txt")
    large_pcb.repair_damaged()

    time = large_pcb.calculate_print_time_in_microsec()
    print(f"Time needed is {time} microseconds")

def solve_part_2():
    large_pcb = PCB("input.txt")
    result = large_pcb.solve_patch_based()

    dump_pcb(large_pcb,line_nums=False,line_chars=True)

    if result:
        print('Solved')
    else:
        print('Not solved')

    time = large_pcb.calculate_print_time_in_microsec()
    print(f"Time needed part 2 is {time} microseconds")

def solve_part_2_anna():
    file = "input.txt"
    large_pcb = PCB(file)
    large_pcb.repair_damaged_2()
    
    #dump_pcb(large_pcb,False)
    dump_pcb(large_pcb,line_nums=False,line_chars=True)

    large_pcb.reset_patches()
    dump_stats(large_pcb)    


def solve_part_2_manual_iteration():
    file = "input_manual_one_patch_left.txt"
    large_pcb = PCB(file)
    large_pcb.repair_damaged_2()
    
    #dump_pcb(large_pcb,False)
    dump_pcb(large_pcb,line_nums=False,line_chars=True)

    large_pcb.update_connected()
    loop_type = large_pcb.check_if_single_loop()
    if loop_type == LoopType.SINGLE_LOOP_ALL:
        print("Solved!")
    elif loop_type == LoopType.AT_LEAST_ONE_LOOP_NOT_ALL:
        print("Oeps, not solved but found loop")
        print("Set manual fills of loop back to . :-(")
        manual_filled:set[str] = set(["|","-","F","L","7","J"])
        for row in large_pcb.tiles:
            for tile in row:
                if tile.visited and tile.org_name in manual_filled:
                    tile.set_tile_type(TILE_TYPES["."])
        dump_pcb(large_pcb,line_nums=False,line_chars=True)
    else:
        print("Solution might still be possible")

def solve_part_2_manual():
    #manual_pcb = PCB("input_org_maual_1.txt")
    #manual_pcb.solve()
    #print(manual_pcb.get_nr_of_chains()) # = 786 vs 140*140 = 19_600 cells? vs 1897 damaged cells?
    # 786 on one side each chain can be connected to 2,3,4 8 at most
    #dump_pcb(manual_pcb,False)

    #manual_pcb = PCB("input_org_manual_2_col_20_row99.txt")
    file = "input_manual_one_patch_left.txt"
    manual_pcb = PCB(file)
    result = manual_pcb.solve()

    if result:
        print('Solved')
    else:
        print('Not solved')

    dump_pcb(manual_pcb,False)

    time = manual_pcb.calculate_print_time_in_microsec()
    print(f"Time needed part 2 is {time} microseconds")

def solve_part_2_old():
    large_pcb = PCB("input.txt")
    large_pcb.repair_damaged()

    dump_pcb(large_pcb,False)

    time = large_pcb.calculate_print_time_in_microsec()
    print(f"Time needed part 1 is {time} microseconds")

    large_pcb.update_connected()
    loop_type = large_pcb.check_if_single_loop() 
    print(f"Loop type is {loop_type}")
    if loop_type != LoopType.NO_LOOP:
        print(f"Error Loop type is {loop_type} expected no loop")

def solve_manual_input():
    test_pcb = PCB("example_manual_1.txt")
    test_pcb.repair_damaged_2()
    
    print("repair_damaged_2 example_manual_1")
    dump_pcb(test_pcb)
    print(test_pcb.solve())
    print("After solve example_manual_1")
    dump_pcb(test_pcb)

def pcb_to_line_chars():
    file = "input.txt"
    large_pcb = PCB(file)
    large_pcb.repair_damaged_2()
    
    dump_pcb(large_pcb,line_nums=False,line_chars=True)

if __name__ == "__main__":
    #solve_part_1()
    solve_part_2()
    #solve_manual_input()
    #solve_part_2()
    #solve_part_2_anna()
    #solve_part_2_manual()
    #solve_part_2_manual_iteration()
    #pcb_to_line_chars()

    