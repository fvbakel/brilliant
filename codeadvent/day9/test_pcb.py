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
        example_pcb.update_connected()
        self.assertEqual(example_pcb.check_if_single_loop(),pcb.LoopType.NO_LOOP)
        self.assertIsNotNone(example_pcb.tiles[0][0].get_next_damaged())
        self.assertIsNotNone(example_pcb.tiles[0][1].get_next_damaged())

        example_pcb.initial_fill_possible_types()
        self.assertEqual(len(example_pcb.tiles[0][1].possible_types),1)
        self.assertEqual(len(example_pcb.tiles[1][1].possible_types),2)

    def test_example_2(self):
        example_pcb = pcb.PCB("example_input.txt")
        example_pcb.repair_damaged_2()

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
        example_pcb.update_connected()
        self.assertEqual(example_pcb.get_nr_of_chains(),8)

    def test_tiny(self):
        tiny_pcb = pcb.PCB("example_tiny.txt")
        self.assertEqual(tiny_pcb.calculate_print_time_in_microsec(),50104)
        tiny_pcb.update_connected()
        self.assertEqual(tiny_pcb.tiles[0][0].connected[pcb.Direction.RIGHT].tile_type.name,"-")
        self.assertEqual(tiny_pcb.tiles[0][0].connected[pcb.Direction.DOWN].tile_type.name,"|")

        self.assertEqual(tiny_pcb.tiles[0][1].connected[pcb.Direction.LEFT].tile_type.name,"F")
        self.assertEqual(tiny_pcb.tiles[0][1].connected[pcb.Direction.RIGHT].tile_type.name,"7")

        self.assertEqual(tiny_pcb.check_if_single_loop(),pcb.LoopType.SINGLE_LOOP_ALL)

        self.assertIsNone(tiny_pcb.tiles[0][0].get_next_damaged())
        tiny_pcb.initial_fill_possible_types()
        self.assertEqual(tiny_pcb.get_nr_of_chains(),1)



    def test_solve(self):
            tiny_pcb = pcb.PCB("example_tiny.txt")
            self.assertTrue(tiny_pcb.solve())

        #    example_pcb = pcb.PCB("example_input.txt")
            #self.assertTrue(example_pcb.solve())

           # example_pcb.solve()
           # print("Solution example_input")
           # dump_pcb(example_pcb)


            test_pcb = pcb.PCB("example_manual_1.txt")
            test_pcb.repair_damaged_2()
            
            print("repair_damaged_2 example_manual_1")
            pcb.dump_pcb(test_pcb)
            test_pcb.solve()
            print("After solve example_manual_1")
            pcb.dump_pcb(test_pcb)
     #       self.assertTrue(test_pcb.solve())
     #       print("Solution example_manual_1")

     #       print("Manual 2")
     #       test_pcb = pcb.PCB("example_manual_2.txt")
     #       test_pcb.repair_damaged_2()

     #       print("repair_damaged_2 example_manual_2")
     #       dump_pcb(test_pcb)

        #    self.assertTrue(test_pcb.solve())
        #    dump_pcb(test_pcb)
        #    print("Solution example_manual_2")
        #    dump_pcb(example_pcb)

    def test_solve_large(self):
        # large pcb has 32 damaged remaining, at least 2^32 possible solutions = 4_294_967_296
        large_pcb = pcb.PCB("example_large.txt")
        self.assertTrue(large_pcb.solve())
        pcb.dump_pcb(large_pcb)

        self.assertEqual(large_pcb.calculate_print_time_in_microsec(),2663193)

    def test_solve_large_patch_based(self):
        large_pcb = pcb.PCB("example_large.txt")
        
        self.assertTrue(large_pcb.solve_patch_based())
        pcb.dump_pcb(large_pcb)
    
        self.assertEqual(large_pcb.calculate_print_time_in_microsec(),2663193)

    def test_specific_patch(self):
        large_pcb = pcb.PCB("input.txt")
        large_pcb.repair_damaged_2()
        large_pcb.reset_patches()

        #solved = large_pcb.solve_patch_based()

        patch_to_do = None
        for patch in large_pcb.patches:
            if patch.id == '0-127':
                patch_to_do = patch
        self.assertIsNotNone(patch_to_do)
        if patch_to_do is not None:
            self.assertTrue(large_pcb.solve_one_patch(patch_to_do))
        large_pcb.reset_patches()
        patch_to_do = None
        for patch in large_pcb.patches:
            if patch.id == '2-125':
                patch_to_do = patch
        self.assertIsNotNone(patch_to_do)
        if patch_to_do is not None:
            self.assertTrue(large_pcb.solve_one_patch(patch_to_do))

    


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
        large_pcb.update_connected()
        self.assertEqual(large_pcb.check_if_single_loop(),pcb.LoopType.NO_LOOP)

        large_pcb.initial_fill_possible_types()

    def test_large_2(self):
        large_pcb = pcb.PCB("example_large.txt")
        large_pcb.repair_damaged_2()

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

    def test_large_patches(self):
        large_pcb = pcb.PCB("example_large.txt")
        large_pcb.repair_damaged_2()

        large_pcb.reset_patches()

        pcb.dump_pcb(large_pcb,line_nums=False,line_chars=True)
        pcb.dump_stats(large_pcb)

        self.assertEqual(len(large_pcb.patches),2)
