
from enum import Enum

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

    def try_solve(self):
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
        if self.place.solved and not self.place_1.solved and self.place_2.solved:
            self.place_2.solved = True
            self.place_2.x = self.place.x + (self.place.x - self.place_1.x)
            self.place_2.y = self.place.y + (self.place.y - self.place_1.y)
            progress = True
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


def solve_part_1():
    collection = PlaceCollection("input.txt")
    collection.print_stats()
    collection.dump_places()
    collection.solve()
    print(f"SHOVEL is at: {collection.places['SHOVEL'].x},{collection.places['SHOVEL'].y}")
    

if __name__ == "__main__":
    solve_part_1()
