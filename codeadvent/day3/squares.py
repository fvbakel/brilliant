class MapOfSquares():

    def __init__(self,map:list[str]):
        self.tree = "#"
        self.ground = "."
        self.map = map
        self.h = len(self.map)
        self.w = len(self.map[0])
        self.max_size = self._calculate_max_square()

    def _calculate_max_square(self):
        if self.h > self.w :
            return self.w
        else:
            return self.h

    def count_squares(self):
        count = 0
        for i in range(2,self.max_size + 1):
            count += self.count_squares_of_size(i)
        return count

    def count_squares_of_size(self, size:int):
        count = 0

        for start_line in range(0,self.h - size + 1):
            for start_col in range(0,self.w - size + 1):
                if (self.map[start_line][start_col] != self.tree):
                    continue
                if (self.map[start_line][start_col + size -1] != self.tree):
                    continue
                if (self.map[start_line + size -1][start_col] != self.tree):
                    continue
                if (self.map[start_line + size -1][start_col + size -1] != self.tree):
                    continue
                count += 1

        return count

if __name__ == "__main__":
    with open("input.txt","r") as f:
        map_list = f.readlines()
        map = MapOfSquares(map_list)
        nr = map.count_squares()
        print(f"part 1, nr of squares = {nr}")