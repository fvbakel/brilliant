class MapOfSquares():

    def __init__(self,map:list[str]):
        self.tree = "#"
        self.ground = "."
        self.map = map
        self.h = len(self.map)
        self.w = len(self.map[0])
        self.max_size = self._calculate_max_square()
        self.include_rotated = False

    def _calculate_max_square(self):
        if self.h > self.w :
            return self.w
        else:
            return self.h

    def is_valid_line(self,line):
        if line < 0:
            return False
        if line >= self.h:
            return False
        return True

    def is_valid_col(self,col):
        if col < 0:
            return False
        if col >= self.w:
            return False
        return True

    def count_squares(self):
        count = 0
        for line in range(0,self.h):
            for col in range(0,self.w):
                count += self.count_squares_for_cell(line,col)
        return count

    def is_square(self,line:int,col,size:int,off_set:int=0):
        if (self.map[line][col] != self.tree):
            return 0
        
        p2_line = line + off_set
        p2_col = col + size -1
        if not self.is_valid_line(p2_line) or not self.is_valid_col(p2_col):
            return 0
        if (self.map[p2_line][p2_col] != self.tree):
            return 0
        
        p3_line = p2_line + size -1
        p3_col = p2_col - off_set
        if not self.is_valid_line(p3_line) or not self.is_valid_col(p3_col):
            return 0
        if (self.map[p3_line ][p3_col] != self.tree):
            return 0

        p4_line = p3_line - off_set
        p4_col = p3_col -size + 1
        if not self.is_valid_line(p4_line) or not self.is_valid_col(p4_col):
            return 0
        if (self.map[p4_line ][p4_col] != self.tree):
            return 0
        return 1

    def count_squares_of_size(self, size:int):
        count = 0
        for start_line in range(0,self.h - size + 1):
            for start_col in range(0,self.w - size + 1):
                count += self.is_square(start_col,start_line,size)
        return count

    def count_squares_for_cell(self,line:int,col:int):
        if self.map[line][col] != self.tree:
            return 0
        count = 0
        for size in range(2,self.max_size + 1):
            if self.include_rotated:
                for offset in range(0,self.max_size + 1):
                    count += self.is_square(line,col,size,offset)
            else:
                count += self.is_square(line,col,size,0)
        return count


if __name__ == "__main__":
    with open("input.txt","r") as f:
        map_list = f.readlines()
        map = MapOfSquares(map_list)
        nr = map.count_squares()
        print(f"part 1, nr of squares = {nr}")

        map.include_rotated = True
        nr = map.count_squares()
        print(f"part 2, nr of squares = {nr}")