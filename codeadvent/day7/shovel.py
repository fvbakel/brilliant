
from enum import Enum

UNKOWN = -1

class DefinitionType(Enum):
    UNKOWN  = 'unknown'
    AT      = 'at'
    BETWEEN = 'between'
    FROM    = 'from'


class Place():
        
    def __init__(self,id:str,collection:PlaceCollection,definition:str = ''):
           self.id = id
           self.collection = collection
           self.definition = definition
           self.x = UNKOWN
           self.y = UNKOWN
           self.solved = False
           self.depends_on:list[Place] = []
           self.type:DefinitionType = DefinitionType.UNKOWN
           # below is for from type only
           self.delta_x = UNKOWN
           self.delta_y = UNKOWN

    def parse_definition(self):
        # examples
        # at 10606,13707
        # +17,-161 from A
        # between E and B
        if self.definition[0] == 'a':
            self.type = DefinitionType.AT
            self.parse_definition_at()
        elif self.definition[0] == 'b':
            self.type = DefinitionType.BETWEEN
            self.parse_definition_between()
        elif "from" in  self.definition:
            self.type = DefinitionType.FROM
            self.parse_definition_from()

    def parse_definition_at(self):
        # example: at 10606,13707
        fields = self.definition[3:].split(",")
        if len(fields) != 2:
            raise(ValueError(f"For [at] we expect 2 fields separated by a comma {self.definition} does not match"))
        self.x = int(fields[0])
        self.y = int(fields[1])
        self.solved = True

    def parse_definition_between(self):
        # example between E and B
        fields = self.definition[8:].split(" and ")
        if len(fields) != 2:
            raise(ValueError(f"For [between] we expect 2 fields separated by [ and ] {self.definition} does not match"))
        self.depends_on.append(self.collection.get_or_create(fields[0]))
        self.depends_on.append(self.collection.get_or_create(fields[1]))

    def parse_definition_from(self):
        # example +17,-161 from A
        fields = self.definition.split(" from ")
        if len(fields) != 2:
            raise(ValueError(f"For [from] we expect 2 fields separated by [ from ] {self.definition} does not match"))
        self.depends_on.append(self.collection.get_or_create(fields[1]))

        delta_fields = fields[0].split(",")
        if len(delta_fields) != 2:
            raise(ValueError(f"For [from] we expect to start with two numbers separated by a comma {self.definition} does not match"))
        self.delta_x = int(delta_fields[0])
        self.delta_y = int(delta_fields[1])
    
class PlaceCollection():

    def __init__(self,input_file:str):
        self.input_file = input_file
        self.places:dict[str,Place] = dict()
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
                self.get_or_create(line_fields[0],line_fields[1])

    def get_or_create(self,id:str,definition:str = ''):
        if id not in self.places:
            self.places[id] = Place(id,self,definition)
        if definition != '':
            self.places[id].definition = definition
            self.places[id].parse_definition()
        return self.places[id]

    def print_stats(self):
        print(f"Nr of unique places: {len(self.places)}")
        nr_found = len([place for place in self.places.values() if place.solved])
        print(f"Nr of solved places: {nr_found}")
        nr_found = len([place for place in self.places.values() if place.type == DefinitionType.UNKOWN])
        print(f"Nr of undefined places: {nr_found}")
        nr_found = len([place for place in self.places.values() if place.type == DefinitionType.AT])
        print(f"Nr of at places: {nr_found}")
        nr_found = len([place for place in self.places.values() if place.type == DefinitionType.FROM])
        print(f"Nr of from places: {nr_found}")
        nr_found = len([place for place in self.places.values() if place.type == DefinitionType.BETWEEN])
        print(f"Nr of between places: {nr_found}")

    def dump_places(self):
        with open("output.txt","w") as output:
            for place in self.places.values():
                output.write(f"{place.id}|{place.solved}|{place.type}|{place.definition}\n")


def solve_part_1():
    collection = PlaceCollection("input.txt")
    collection.print_stats()
    collection.dump_places()
    

if __name__ == "__main__":
    solve_part_1()
