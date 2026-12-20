from graph import Graph,Node,Edge,SearchCondition

class NrOfChilds(SearchCondition):

    def __init__(self,nr_of_childs:int):
        self.nr_of_childs = nr_of_childs

    def check(self,current:Node) -> bool:
        return len(current.child_edges) == self.nr_of_childs

class NrOfUnvisitedChilds(SearchCondition):

    def __init__(self,nr_of_childs:int):
        self.nr_of_childs = nr_of_childs

    def check(self,current:Node) -> bool:
        nr_found = len([edge.child for edge in current.child_edges if not edge.child.visited])
        return nr_found == self.nr_of_childs


class Field():

    def __init__(self,input_file:str):
        self.input_file = input_file

        self.is_field_corner = NrOfChilds(2)
        self.is_field_edge = NrOfChilds(3)
        self.is_field_midle  = NrOfChilds(4)

        self.is_unvisit_corner = NrOfUnvisitedChilds(2)
        self.is_unvisit_edge = NrOfUnvisitedChilds(3)
        self.is_unvisit_midle  = NrOfUnvisitedChilds(4)

        self._load()

    def _load(self):
        self.graph = Graph()
        with open(self.input_file,"r") as input:
            for line in input:
                line = line.strip() 
                # example lines
                # 7-8
                # 6-9,8
                line_fields = line.split("-")
                if len(line_fields) != 2:
                    raise(ValueError(f"Unable to parse line [{line}] Expect two fields in each line seperated by a -"))
                parent_node = self.graph.get_or_create(line_fields[0])
                child_id_fields = line_fields[1].split(",")
                for child_id in child_id_fields:
                    child_node = self.graph.get_or_create(child_id)
                    self.graph.create_edge_pair(parent_node,child_node)

    def find_center(self):
        center_node:Node|None = None
        self.graph.reset()
        round = 0
        while center_node is None:
            nodes:set[Node] = set()
            round += 1
            print(f"Round {round}")
            for node in self.graph.nodes.values():
                if node.visited:
                    continue
                nr_found = len([edge.child for edge in node.child_edges if not edge.child.visited])
                if nr_found == 0:
                    # this must be the center node
                    center_node = node
                    break
                if nr_found == 1:
                    raise(ValueError("Should not be possible to have only 1 unvisited child"))
                if nr_found == 2 or nr_found == 3:
                    nodes.add(node)
                if nr_found == 4:
                    continue
                if nr_found > 4:
                    raise(ValueError("Should not be possible to have more than 4 unvisited children"))
            print(f"Round {round} nr visited {len(nodes)}")
            if len(nodes) == 0 and center_node is None:
                raise(ValueError("Expected to always find the center if no new visits"))
            for node in nodes:
                node.visited = True
        return center_node

    def place_on_grid(self):
        grid:list[list[Node]]=list()
        self.graph.reset()
        self.visit_first_row(grid)
        size = len(grid[0])
        while len(grid) < size:
            self.visit_next_row(grid)
        return grid

    def visit_next_row(self, grid:list[list[Node]]):
        next_row = len(grid)
        previous_row = next_row -1
        grid.append([])
        
        for node in grid[previous_row]:
            nr_found = self.get_nr_unvisited_children(node)
            if nr_found != 1:
                print(f"handling node {node.id}")
                for edge in node.child_edges:
                    print(f"child {edge.child.id} {edge.child.visited}")
                for row in grid:
                    print(row)
                raise(ValueError(f"For next row we expect always 1 unvisited child but found {nr_found} for {node.id} in row {previous_row}"))
            next_node = [edge.child for edge in node.child_edges if not edge.child.visited][0]
            grid[next_row].append(next_node)
            next_node.visited = True
    
    def visit_first_row(self, grid:list[list[Node]]):
        grid.append([])
        # get a random corner nd place at left top
        corner = list(self.get_corners())[0]
        grid[0].append(corner)
        # pick random side and place on grid
        grid[0].append(list(corner.child_edges)[0].child)

        previous_node = grid[0][0]
        current_node = grid[0][1]
        corner_found = False
        while not corner_found:
            for child in [edge.child for edge in current_node.child_edges if not edge.child.visited]:
                if child == previous_node:
                    continue
                nr_found = len([edge.child for edge in child.child_edges if not edge.child.visited])
                if nr_found < 2:
                    raise(ValueError("Should not be possible to have less than 2 unvisited children"))
                if nr_found == 2 or nr_found == 3:
                    grid[0].append(child)
                    previous_node = current_node
                    current_node = child
                    if nr_found == 2:
                        corner_found = True
                    break
                if nr_found == 4:
                    continue
                if nr_found > 4:
                    raise(ValueError("Should not be possible to have more than 4 unvisited children"))
                
        for node in grid[0]:
            node.visited = True

    def find_in_grid(self,grid:list[list[Node]],node_id:str):
        node_to_find = self.graph.get_node(node_id)
        for row_index,row in enumerate(grid):
            for col_index,node in enumerate(row):
                if node == node_to_find:
                    return (row_index,col_index)
        raise(ValueError(f"Unexpected id {node_id}"))
    @staticmethod          
    def get_nr_unvisited_children(node:Node):
        return len([edge.child for edge in node.child_edges if not edge.child.visited])

        
    def get_corners(self):
        corners:set[Node] = set()
        for node in self.graph.nodes.values():
            if self.is_field_corner.check(node):
                corners.add(node)
        return corners

def rotate_90(grid:list[list[Node]]):
    new_grid:list[list[Node]] = list()
    size = len(grid)
    col = 0
    while col < size:
        new_row = col
        new_grid.append(list())
        row = 0
        while row < size:
            new_grid[new_row].append(grid[row][col])
            row += 1
        col += 1
    return new_grid

def transpose(x,y,delta_x,delta_y):
    return x+delta_x, y + delta_y

def solve_part_2():
    field = Field("input.txt")
    print(f"Number of nodes {len(field.graph.nodes)}")
    print(f"Number of edges {len(field.graph.edges)}")
    grid = field.place_on_grid()

    one     = field.find_in_grid(grid,"1")
    two     = field.find_in_grid(grid,"2")
    three   = field.find_in_grid(grid,"3")
    print(f"original pos ={one} 2={two} 3={three}")

    rot_90 = rotate_90(grid)
    one     = field.find_in_grid(rot_90,"1")
    two     = field.find_in_grid(rot_90,"2")
    three   = field.find_in_grid(rot_90,"3")
    target  = field.find_in_grid(rot_90,"2026")
    print(f"After rotate 90 1={one} 2={two} 3={three}")

    rot_180 = rotate_90(rot_90)
    one     = field.find_in_grid(rot_180,"1")
    two     = field.find_in_grid(rot_180,"2")
    three   = field.find_in_grid(rot_180,"3")
    target  = field.find_in_grid(rot_180,"2026")
    print(f"After rotate 180 1={one} 2={two} 3={three}")

    one    = transpose(one[0],one[1],20,26)
    two    = transpose(two[0],two[1],20,26)
    three  = transpose(three[0],three[1],20,26)
    target = transpose(target[0],target[1],20,26)
    print(f"After transpose 1={one} 2={two} 3={three} target={target}")

    

def solve_part_1():
    field = Field("input.txt")
    print(f"Number of nodes {len(field.graph.nodes)}")
    print(f"Number of edges {len(field.graph.edges)}")
    center = field.find_center()
    print(f"the center is {center.id}")

if __name__ == "__main__":
    solve_part_2()
    


