import unittest
import pcb

class TestPcb(unittest.TestCase):

    def test_example(self):
        example_pcb = pcb.PCB("example_input.txt")
        example_pcb.repair_damaged()

        self.assertEqual(example_pcb.tiles[0][0].tile_type.name,"F")
        self.assertEqual(example_pcb.tiles[0][1].tile_type.name,"-")

        expected = [
            "F-7#F7",
            "L.....",
            "F..JF.",
            "L..7..",
            "F.....",
            "L-J#LJ"
        ]

        for row_index,row in enumerate(example_pcb.tiles):
            line = ''
            for tile in row:
                line += tile.tile_type.name
            self.assertEqual(line,expected[row_index])

        self.assertEqual(example_pcb.calculate_print_time_in_microsec(),290521)

    def test_tiny(self):
        tiny_pcb = pcb.PCB("example_tiny.txt")
        self.assertEqual(tiny_pcb.calculate_print_time_in_microsec(),50104)

    def test_large(self):
        large_pcb = pcb.PCB("example_large.txt")
        large_pcb.repair_damaged()

        expected = [
            "F7F-.....7",
            "|||F..|L..",
            "..||FJL-..",
            "...LJF-..J",
            "L..7#L..-7",
            "F..JF-.F7|",
            "|F7#L..|||",
            "|||F...JLJ",
            "||||..---7",
            "LJLJL----J"
        ]

        for row_index,row in enumerate(large_pcb.tiles):
            line = ''
            for tile in row:
                line += tile.tile_type.name
            print(f"{row_index:2d} : {line}")

        for row_index,row in enumerate(large_pcb.tiles):
            line = ''
            for tile in row:
                line += tile.tile_type.name
            self.assertEqual(line,expected[row_index])

        self.assertEqual(large_pcb.calculate_print_time_in_microsec(),1853455)