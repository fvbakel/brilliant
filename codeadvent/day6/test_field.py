import unittest
import field as fld


class TestField(unittest.TestCase):

    def test_example_field(self):
        field = fld.Field("input_example.txt")

        self.assertEqual(len(field.graph.nodes), 9)

        corners = field.get_corners()
        self.assertEqual(len(corners), 4)

        center = field.find_center()
        self.assertEqual(center.id,"6")

        grid = field.place_on_grid()
        for row in grid:
            print(row)


    def test_small_field(self):
        """
        10,11,12,13,19
        20,21,22,23,29
        30,31,32,33,39
        40,41,42,43,49
        50,51,52,53,59
        """
        field = fld.Field("test_small.txt")
        
        self.assertEqual(len(field.graph.nodes), 25)

        corners = field.get_corners()
        self.assertEqual(len(corners), 4)

        center = field.find_center()
        self.assertEqual(center.id,"32")

        grid = field.place_on_grid()
        for row in grid:
            print(row)