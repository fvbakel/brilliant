import squares as sq
import unittest

class TestSquare(unittest.TestCase):

    def test_square_count(self):
        map_list =["##","##"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares_of_size(2),1)

        map_list  = [   "#..#",
                        "....",
                        "....",
                        "#..#"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares_of_size(2),0)
        self.assertEqual(map.count_squares_of_size(4),1)
        self.assertEqual(map.count_squares(),1)

        map_list  = [   "#...#",
                        ".....",
                        ".....",
                        ".....",
                        "#...#"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),1)

        map_list  = [   ".....",
                        ".....",
                        ".##..",
                        ".##..",
                        "....."]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),1)

        map_list  = [   "#.###",
                        ".##.#",
                        "##.##",
                        ".#.#.",
                        ".##.#"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),1)

        map_list  = [   "#..#",
                        ".##.",
                        ".##.",
                        "#..#"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),2)

        map_list  = [   "#...#",
                        ".....",
                        "..#.#",
                        ".....",
                        "#.#.#"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),2)

        map_list  = [   "#...#..",
                        ".......",
                        "..#...#",
                        ".......",
                        "#...#..",
                        ".......",
                        "..#...#"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),2)

        map_list  = [   ".##..",
                        ".##.#",
                        ".....",
                        "#.##.",
                        "..##."]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),2)

        map_list  = [   "#.#.#",
                        ".....",
                        "#.#.#",
                        ".....",
                        "#.#.#"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),5)

        map_list  = [   "#####",
                        "#####",
                        "#####",
                        "#####",
                        "#####"]
        map = sq.MapOfSquares(map_list)
        self.assertEqual(map.count_squares(),30)


    def test_rotated_squares(self):
        map_list  = [   "#...#",
                        ".....",
                        ".....",
                        ".....",
                        "#...#"]
        map = sq.MapOfSquares(map_list)
        map.include_rotated = True
        self.assertEqual(map.count_squares(),1)

        map_list  = [   ".#...",
                        "....#",
                        ".....",
                        "#....",
                        "...#."]
        map = sq.MapOfSquares(map_list)
        map.include_rotated = True
        self.assertEqual(map.count_squares(),1)

        map_list  = [   "..#..",
                        ".....",
                        "#...#",
                        ".....",
                        "..#.."]
        map = sq.MapOfSquares(map_list)
        map.include_rotated = True
        self.assertEqual(map.count_squares(),1)

        map_list  = [   "....#..",
                        ".......",
                        "#......",
                        ".......",
                        "......#",
                        ".......",
                        "..#...."]
        map = sq.MapOfSquares(map_list)
        map.include_rotated = True
        self.assertEqual(map.count_squares(),1)

        map_list  = [   "#..#..#",
                        ".......",
                        ".......",
                        "#..#..#",
                        ".......",
                        ".......",
                        "#..#..#"]
        map = sq.MapOfSquares(map_list)
        map.include_rotated = True
        self.assertEqual(map.count_squares(),6)

        map_list  = [   "..#....",
                        "....#..",
                        ".#....#",
                        "...#...",
                        "#....#.",
                        "..#....",
                        "....#.."]
        map = sq.MapOfSquares(map_list)
        map.include_rotated = True
        self.assertEqual(map.count_squares(),6)

        map_list  = [   "#.###",
                        ".##.#",
                        "##.##",
                        ".#.#.",
                        ".##.#"]
        map = sq.MapOfSquares(map_list)
        map.include_rotated = True
        self.assertEqual(map.count_squares(),5)

        map_list  = [   "#######",
                        "#######",
                        "#######",
                        "#######",
                        "#######",
                        "#######",
                        "#######"]
        map = sq.MapOfSquares(map_list)
        map.include_rotated = True
        self.assertEqual(map.count_squares(),196)