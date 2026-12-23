
from enum import Enum
from graph import Graph,Node,Edge,EdgePair,Graph2Dot
import sympy

UNKOWN = -1

class DefinitionType(Enum):
    UNKOWN  = 'unknown'
    AT      = 'at'
    BETWEEN = 'between'
    FROM    = 'from'


class Definition:

    def __init__(self,definition:str,place:Place,collection:PlaceCollection):
        self.definition = definition
        self.place:Place = place
        self.type:DefinitionType = DefinitionType.UNKOWN
        self.collection = collection
        self.place.definitions.add(self)
        self.solved = False

    def try_solve(self)->bool:
        return False

    def get_related_places(self):
        return {self.place,}

    def __str__(self):
        return f"{self.place.id} {self.definition}"

class DefinitionAt(Definition):
    def __init__(self,definition:str,place:Place,collection:PlaceCollection):
        super().__init__(definition,place,collection)
        self.type = DefinitionType.AT
        # example: at 10606,13707
        fields = definition[3:].split(",")
        if len(fields) != 2:
            raise(ValueError(f"For [at] we expect 2 fields separated by a comma {definition} does not match"))
        self.x = int(fields[0])
        self.y = int(fields[1])

    def try_solve(self):
        progress = False
        if not self.place.solved:
            self.place.solved = True
            self.place.x = self.x
            self.place.y = self.y
            self.solved = True
            progress = True
        return progress

class DefinitionFrom(Definition):
    def __init__(self,definition:str,place:Place,collection:PlaceCollection):
        super().__init__(definition,place,collection)
        self.type = DefinitionType.FROM
        # example +17,-161 from A
        fields = self.definition.split(" from ")
        if len(fields) != 2:
            raise(ValueError(f"For [from] we expect 2 fields separated by [ from ] {self.definition} does not match"))
        self.from_place = self.collection.get_or_create(fields[1])
        self.from_place.definitions.add(self)

        delta_fields = fields[0].split(",")
        if len(delta_fields) != 2:
            raise(ValueError(f"For [from] we expect to start with two numbers separated by a comma {self.definition} does not match"))
        self.delta_x = int(delta_fields[0])
        self.delta_y = int(delta_fields[1])

    def get_related_places(self):
        return {self.place,self.from_place}

    def try_solve(self):
        progress = False
        if not self.place.solved and self.from_place.solved:
            self.place.solved = True
            self.place.x = self.from_place.x + self.delta_x
            self.place.y = self.from_place.y + self.delta_y
            progress = True
        if self.place.solved and not self.from_place.solved:
            self.from_place.solved = True
            self.from_place.x = self.place.x - self.delta_x
            self.from_place.y = self.place.y - self.delta_y
            progress = True
        if progress and self.place.solved and self.from_place.solved:
            self.solved = True
        return progress


class DefinitionBetween(Definition):
    def __init__(self,definition:str,place:Place,collection:PlaceCollection):
        super().__init__(definition,place,collection)
        self.type = DefinitionType.BETWEEN
        # example between E and B
        fields = self.definition[8:].split(" and ")
        if len(fields) != 2:
            raise(ValueError(f"For [between] we expect 2 fields separated by [ and ] {self.definition} does not match"))
        self.place_1 = self.collection.get_or_create(fields[0])
        self.place_2 = self.collection.get_or_create(fields[1])

        self.place_1.definitions.add(self)
        self.place_2.definitions.add(self)

    def get_related_places(self):
        return {self.place,self.place_1,self.place_2}

    def try_solve(self):
        return self.try_solve_normal()

    def try_solve_normal(self):
        progress = False
        if not self.place.solved and self.place_1.solved and self.place_2.solved:
            self.place.solved = True
            self.place.x = self.place_1.x + ((self.place_2.x - self.place_1.x)//2)
            self.place.y = self.place_1.y + ((self.place_2.y - self.place_1.y)//2)
            progress = True
        if self.place.solved and not self.place_1.solved and self.place_2.solved:
            self.place_1.solved = True
            self.place_1.x = self.place.x + (self.place_2.x - self.place.x)
            self.place_1.y = self.place.y + (self.place_2.y - self.place.y)
            progress = True
        if self.place.solved and self.place_1.solved and not self.place_2.solved:
            self.place_2.solved = True
            self.place_2.x = self.place.x + (self.place.x - self.place_1.x)
            self.place_2.y = self.place.y + (self.place.y - self.place_1.y)
            progress = True
        if self.place.solved and not self.place_1.solved and not self.place_2.solved:
            for definition in self.place_1.definitions:
                if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                    if definition.from_place == self.place_2:
                        print("Found special case 1a1")
                    if definition.place == self.place_2:
                        print("Found special case 1a2")
            for definition in self.place_2.definitions:
                if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                    if definition.from_place == self.place_1:
                        print("Found special case 1b1")
                    if definition.place == self.place_1:
                        print("Found special case 1b2")
        if not self.place.solved and self.place_1.solved and not self.place_2.solved:
            for definition in self.place.definitions:
                if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                    if definition.from_place == self.place_2:
                        print("Found special case 2a")
            for definition in self.place_2.definitions:
                if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                    if definition.from_place == self.place:
                        print("Found special case 2b")
        if not self.place.solved and not self.place_1.solved and self.place_2.solved:
            for definition in self.place.definitions:
                if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                    if definition.from_place == self.place_1:
                        print("Found special case 3a")
            for definition in self.place_1.definitions:
                if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                    if definition.from_place == self.place:
                        print("Found special case 3b")
        if progress and self.place.solved and self.place_1.solved and self.place_2.solved:
            self.solved = True
        return progress

    def try_solve_special_case(self):
            progress = False
            if not self.place.solved and self.place_1.solved and self.place_2.solved:
                self.place.solved = True
                self.place.x = self.place_1.x + ((self.place_2.x - self.place_1.x)//2)
                self.place.y = self.place_1.y + ((self.place_2.y - self.place_1.y)//2)
                progress = True
            if self.place.solved and not self.place_1.solved and self.place_2.solved:
                self.place_1.solved = True
                self.place_1.x = self.place.x + (self.place_2.x - self.place.x)
                self.place_1.y = self.place.y + (self.place_2.y - self.place.y)
                progress = True
            if self.place.solved and self.place_1.solved and not self.place_2.solved:
                self.place_2.solved = True
                self.place_2.x = self.place.x + (self.place.x - self.place_1.x)
                self.place_2.y = self.place.y + (self.place.y - self.place_1.y)
                progress = True
            if self.place.solved and not self.place_1.solved and not self.place_2.solved:
                if self.place.id == 'MCVB':
                    print(f'**** Checking MCVB ******')
                print(f'Checking case1 for {self}')
                place_1_from_places:set[Place] = set()
                place_2_from_places:set[Place] = set()
                for definition in self.place_1.definitions:
                    if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                        if self.place_1 == definition.from_place:
                            print(f'Checking case1 for {self} adding to place 1 from places {definition} place: {definition.place}')
                            place_1_from_places.add(definition.place)
                        else:
                            print(f'Checking case1 for {self} adding to place 1 from places {definition} place: {definition.from_place}')
                            place_1_from_places.add(definition.from_place)
                        if definition.from_place == self.place_2:
                            print("Found special case 1a")
                for definition in self.place_2.definitions:
                    if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                        if self.place_2 == definition.from_place:
                            print(f'Checking case1 for {self} adding to place 1 from places {definition} place: {definition.place}')
                            place_2_from_places.add(definition.place)
                        else:
                            print(f'Checking case1 for {self} adding to place 1 from places {definition} place: {definition.from_place}')
                            place_2_from_places.add(definition.from_place)
                        if definition.from_place == self.place_1:
                            print("Found special case 1b")
                for place in place_1_from_places:
                    print(f"Checking case1 for {self} if for {place} there is a betwwen to a place2")
                    for definition in place.definitions:
                        if definition.type == DefinitionType.BETWEEN and isinstance(definition,DefinitionBetween):
                            print(f"Checking case1 for {self} if for {place} there is a betwwen to a place2 checking {definition}")
                            appy_assumption = False
                            if definition.place_1 == place and definition.place_2 in place_2_from_places:
                                print("Found special case 1c")
                                appy_assumption = True
                            if definition.place_2 == place and definition.place_1 in place_2_from_places:
                                print("Found special case 1d")
                                appy_assumption = True
                            if appy_assumption and not definition.place.solved:
                                definition.place.solved = True
                                definition.place.x = self.place.x
                                definition.place.y = self.place.y
                                progress = True
                print(f"Checking case1 for {self} ready\n")
            if not self.place.solved and self.place_1.solved and not self.place_2.solved:
                for definition in self.place.definitions:
                    if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                        if definition.from_place == self.place_2:
                            print("Found special case 2a")
                for definition in self.place_2.definitions:
                    if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                        if definition.from_place == self.place:
                            print("Found special case 2b")
            if not self.place.solved and not self.place_1.solved and self.place_2.solved:
                for definition in self.place.definitions:
                    if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                        if definition.from_place == self.place_1:
                            print("Found special case 3a")
                for definition in self.place_1.definitions:
                    if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                        if definition.from_place == self.place:
                            print("Found special case 3b")
            if progress and self.place.solved and self.place_1.solved and self.place_2.solved:
                self.solved = True
            return progress
    
class Place():
        
    def __init__(self,id:str,collection:PlaceCollection):
           self.id = id
           self.collection = collection
           self.x = UNKOWN
           self.y = UNKOWN
           self.solved = False
           self.definitions:set[Definition] = set()

    def __str__(self):
        return self.id
    
class PlaceCollection():

    def __init__(self,input_file:str):
        self.input_file = input_file
        self.places:dict[str,Place] = dict()
        self.definitions:set[Definition] = set()
        self._load()

    def _load(self):
        with open(self.input_file,"r") as input:
            for line in input:
                line = line.strip()
                # examples
                # A is at 10606,13707
                # B is +17,-161 from A
                # D is between E and B
                line_fields = line.split(" is ")
                if len(line_fields) != 2:
                    raise(ValueError(f"expected 2 fields separated by [ is ] line {line} is not in that format"))
                place = self.get_or_create(line_fields[0])
                self.create_definition(place,line_fields[1])

    def get_or_create(self,id:str):
        if id not in self.places:
            self.places[id] = Place(id,self)
        return self.places[id]

    def create_definition(self,place:Place,definition:str):
            # examples
            # at 10606,13707
            # +17,-161 from A
            # between E and B
            if definition[0] == 'a':
                self.definitions.add(DefinitionAt(definition,place,self))
            elif definition[0] == 'b':
                self.definitions.add(DefinitionBetween(definition,place,self))
            elif "from" in  definition:
                self.definitions.add(DefinitionFrom(definition,place,self))
            else:
                raise(ValueError(f"Value for definition {definition} can not be parsed"))

    def solve(self):
        cycle = 0
        while self.solve_once():
            cycle += 1
        return cycle

    def solve_once(self):
        progress = False
        for definition in self.definitions:
            if definition.solved:
                continue
            if definition.try_solve():
                progress = True
        return progress

 
    def print_stats(self):
        print(f"Nr of unique places: {len(self.places)}")
        nr_found = len([place for place in self.places.values() if place.solved])
        print(f"Nr of solved places: {nr_found}")

        print(f"Nr of unique definitions: {len(self.definitions)}")
        nr_found = len([definition for definition in self.definitions if definition.type == DefinitionType.UNKOWN])
        print(f"Nr of undefined definitions: {nr_found}")
        nr_found = len([definition for definition in self.definitions if definition.type == DefinitionType.AT])
        print(f"Nr of at definitions: {nr_found}")
        nr_found = len([definition for definition in self.definitions if definition.type == DefinitionType.FROM])
        print(f"Nr of from definitions: {nr_found}")
        nr_found = len([definition for definition in self.definitions if definition.type == DefinitionType.BETWEEN])
        print(f"Nr of between definitions: {nr_found}")

    def dump_places(self):
        with open("output_places.txt","w") as output:
            for place in self.places.values():
                definitions = ";".join(str(definition) for definition in (place.definitions))
                output.write(f"{place.id}|{place.solved}|{definitions}\n")

        with open("output_known_places.txt","w") as output:
            for place in self.places.values():
                if place.solved:
                    output.write(f"{place.x},{place.y}\n")

    def get_all_related_definitions(self,place:Place):
        result:set[Definition] = set()
        to_do:set[Definition] = set()
        to_do |= place.definitions
        places_done:set[Place] = set()
        places_done.add(place)
        while len(to_do) > 0:
            definition = to_do.pop()
            result.add(definition)              
            for related_place in definition.get_related_places():
                if related_place not in places_done:
                    places_done.add(related_place)
                    for related_def in related_place.definitions:
                        if related_def not in result:
                            to_do.add(related_def)
        return result

class SympySolver():

    def __init__(self,definitions:set[Definition]):
        self.definitions = definitions
        self.places:set[Place] = set()
        self.symbols:dict[str,sympy.Symbol] = dict()
        self.equations:list[sympy.Equality] = []
        self._fill_places()
        self._make_symbols_for_all_places()
        self._make_equations_for_definitions()

    def _fill_places(self):
        for definition in self.definitions:
            self.places.add(definition.place)
            if definition.type == DefinitionType.AT and isinstance(definition,DefinitionAt):
                pass
            elif definition.type == DefinitionType.BETWEEN and isinstance(definition,DefinitionBetween):
                self.places.add(definition.place_1)
                self.places.add(definition.place_2)
            elif definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                self.places.add(definition.from_place)
            else:
                raise(ValueError(f"Can not handle definition of type {definition.type}"))

    def _make_symbols_for_all_places(self):
        for place in self.places:
            self._make_symbols_for_place(place)

    def _make_symbols_for_place(self,place:Place):
        x_symbol_name = f"{place.id}x"
        y_symbol_name = f"{place.id}y"
        if x_symbol_name not in self.symbols:
            x_symbol = sympy.Symbol(x_symbol_name)
            y_symbol = sympy.Symbol(y_symbol_name)
            self.symbols[x_symbol_name] = x_symbol
            self.symbols[y_symbol_name] = y_symbol

    def _make_equations_for_definitions(self):
        for definition in self.definitions:
            place_x = self.symbols[f"{definition.place.id}x"]
            place_y = self.symbols[f"{definition.place.id}y"]
            if definition.type == DefinitionType.AT and isinstance(definition,DefinitionAt):
                eq_x_1 = sympy.Equality((place_x),definition.x)
                eq_y_1 = sympy.Equality((place_y),definition.y)
                self.equations.append(eq_x_1) # type: ignore
                self.equations.append(eq_y_1) # type: ignore
            elif definition.type == DefinitionType.BETWEEN and isinstance(definition,DefinitionBetween):
                place_1_x =self.symbols[f"{definition.place_1.id}x"]
                place_1_y =self.symbols[f"{definition.place_1.id}y"]
                place_2_x =self.symbols[f"{definition.place_2.id}x"]
                place_2_y =self.symbols[f"{definition.place_2.id}y"]

                eq_x_1 = sympy.Equality((2*place_x - place_1_x - place_2_x),0) # type: ignore
                eq_y_1 = sympy.Equality((2*place_y - place_1_y - place_2_y),0) # type: ignore
                
                self.equations.append(eq_x_1) # type: ignore
                self.equations.append(eq_y_1) # type: ignore
            elif definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
                from_place_x =self.symbols[f"{definition.from_place.id}x"]
                from_place_y =self.symbols[f"{definition.from_place.id}y"]

                eq_x_1 = sympy.Equality((place_x - from_place_x),definition.delta_x) # type: ignore
                eq_y_1 = sympy.Equality((place_y - from_place_y),definition.delta_y) # type: ignore
                
                self.equations.append(eq_x_1) # type: ignore
                self.equations.append(eq_y_1) # type: ignore
            else:
                raise(ValueError(f"Can not handle definition of type {definition.type}"))

    def solve(self):
        equations = tuple(self.equations)
        symbols = tuple(self.symbols.values())
        solution = sympy.solve(equations,symbols)
        print(f"solutuon = {solution}")

        for place in self.places:
            place_x = self.symbols[f"{place.id}x"]
            place_y = self.symbols[f"{place.id}y"]
            if place_x not in solution:
                continue
            if place_y not in solution:
                continue
            if not isinstance(solution[place_x],sympy.Integer):
                continue
            if not isinstance(solution[place_y],sympy.Integer):
                continue
            place.solved = True
            place.x = int(solution[place_x])
            place.y = int(solution[place_y])

def make_between_graph(definitions:set[Definition],mode = 2):
    graph = Graph()
    for definition in definitions:
        if definition.type == DefinitionType.BETWEEN and isinstance(definition,DefinitionBetween):
            parent = graph.get_or_create(definition.place.id)
            child_1 = graph.get_or_create(definition.place_1.id)
            child_2 = graph.get_or_create(definition.place_2.id)
            if mode == 0:
                graph.create_edge_pair(parent,child_1)
                graph.create_edge_pair(parent,child_2)
            elif mode == 1:
                graph.create_edge(parent,child_1)
                graph.create_edge(parent,child_2)
            else:  
                between_node_id = f"{parent.id} between {child_1.id} and {child_2.id}"
                between_node = graph.get_or_create(between_node_id)
                graph.create_edge(parent,between_node)
                graph.create_edge(between_node,child_1)
                graph.create_edge(between_node,child_2)
    return graph

def make_graph(definitions:set[Definition],mode = 2):

    def get_node_for_place(place:Place):
        node = graph.get_or_create(place.id)
        node.visited = place.solved
        return node

    graph = Graph()
    for definition in definitions:
        parent = get_node_for_place(definition.place)
        if definition.type == DefinitionType.BETWEEN and isinstance(definition,DefinitionBetween):
            child_1 = get_node_for_place(definition.place_1)
            child_2 = get_node_for_place(definition.place_2)
            if mode == 0:
                graph.create_edge_pair(parent,child_1)
                graph.create_edge_pair(parent,child_2)
            elif mode == 1:
                graph.create_edge(parent,child_1)
                graph.create_edge(parent,child_2)
            else:  
                between_node_id = f"{parent.id} between {child_1.id} and {child_2.id}"
                between_node = graph.get_or_create(between_node_id)
                graph.create_edge(parent,between_node)
                graph.create_edge(between_node,child_1)
                graph.create_edge(between_node,child_2)
        if definition.type == DefinitionType.FROM and isinstance(definition,DefinitionFrom):
            child = get_node_for_place(definition.from_place)
            if mode == 0:
                graph.create_edge_pair(parent,child)
            elif mode == 1:
                edge = graph.create_edge(parent,child)
                if edge is not None:
                    edge.active = False
            else:  
                from_node_id = f"{parent.id} {definition.delta_x},{definition.delta_y} from {child.id}"
                from_node = graph.get_or_create(from_node_id)
                graph.create_edge(parent,from_node)
                graph.create_edge(from_node,child)
        
    return graph

def check_assumption(collection:PlaceCollection):
    for definition in collection.definitions:
        if definition.solved and definition.type == DefinitionType.BETWEEN and isinstance(definition,DefinitionBetween):
            if definition.place_1.x > definition.place_2.x:
                print(f'assumption about between that place_1 is aways on the left is not true for {definition}')
            if definition.place_1.y > definition.place_2.y:
                print(f'assumption about between that place_1 is aways on the left is not true for {definition}')
            if definition.place_1.x == definition.place_2.x:
                print(f'assumption about between that verticals to no occur not true for {definition}')
            if definition.place_1.y > definition.place_2.y:
                print(f'assumption about between that horizontals do no occur not true for {definition}')

def analyze_extra(collection:PlaceCollection):
    print(f"MCVB is at: {collection.places['MCVB'].x},{collection.places['MCVB'].y}")

    definitions_for_x = collection.get_all_related_definitions(collection.places['X'])
    with open("output_definitions_for_x.txt","w") as output:
        for definition in definitions_for_x:
            output.write(f"{definition}|{definition.solved}\n")

    graph = make_between_graph(definitions_for_x,mode = 1)
    to_dot = Graph2Dot(graph=graph)
    to_dot.render("output_between_graph.dot","./")

    graph = make_graph(definitions_for_x,mode = 2)
    to_dot = Graph2Dot(graph=graph)
    to_dot.render("output_graph_mode_2.dot","./")

    graph = make_graph(definitions_for_x,mode = 1)
    to_dot = Graph2Dot(graph=graph)
    to_dot.render("output_graph_mode_1.dot","./")

def solve_part_1():
    collection = PlaceCollection("input.txt")
    print("Before solve")
    collection.print_stats()
    collection.solve()
    
    print("After solve")
    collection.print_stats()
    collection.dump_places()

    print(f"SHOVEL is at: {collection.places['SHOVEL'].x},{collection.places['SHOVEL'].y}")
    print(f"X is at: {collection.places['X'].x},{collection.places['X'].y}")

def solve_part_2():
    collection = PlaceCollection("input.txt")
    shovel = collection.places['SHOVEL']
    definitions = collection.get_all_related_definitions(shovel)
    solver = SympySolver(definitions)
    solver.solve()

    print(f"SHOVEL is at: {shovel.x},{shovel.y}")

    big_X = collection.places['X']
    definitions = collection.get_all_related_definitions(big_X)
    solver = SympySolver(definitions)
    solver.solve()
    print(f"X is at: {big_X.x},{big_X.y}")


if __name__ == "__main__":
    solve_part_1()
    print(f"Now with sympy solution")
    solve_part_2()


