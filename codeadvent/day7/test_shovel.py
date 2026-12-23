import unittest
import shovel as sh

class TestPlaces(unittest.TestCase):

    def test_example_places(self):
        collection = sh.PlaceCollection("test_input.txt")
        self.assertFalse(collection.places['A'].solved)
 
        self.assertFalse(collection.places['B'].solved)
        
        self.assertFalse(collection.places['SHOVEL'].solved)
        self.assertEqual(collection.places['SHOVEL'].x,sh.UNKOWN)
        self.assertEqual(collection.places['SHOVEL'].y,sh.UNKOWN)


        self.assertEqual(len(collection.places['X'].definitions),1)
        self.assertEqual(len(collection.places['Q'].definitions),1)
        self.assertEqual(collection.places['Q'].definitions,collection.places['X'].definitions)

        collection.solve_once()
        self.assertTrue(collection.places['A'].solved)
        self.assertEqual(collection.places['A'].x,10606)
        self.assertEqual(collection.places['A'].y,13707)

        collection.solve_once()
        self.assertTrue(collection.places['B'].solved)
        self.assertEqual(collection.places['B'].x,10623)
        self.assertEqual(collection.places['B'].y,13546)

        collection.solve()
        self.assertTrue(collection.places['E'].solved)
        self.assertEqual(collection.places['SHOVEL'].x,10185)
        self.assertEqual(collection.places['SHOVEL'].y,13797)

    def test_places_input(self):
        collection = sh.PlaceCollection("input.txt")

        # WJG is at 14361,13845
        self.assertFalse(collection.places['WJG'].solved)
        collection.solve_once()
        self.assertTrue(collection.places['WJG'].solved)
        self.assertEqual(collection.places['WJG'].x,14361)
        self.assertEqual(collection.places['WJG'].y,13845)

        collection.solve()
        #10495,13511
        self.assertTrue(collection.places['SHOVEL'].solved)
        self.assertEqual(collection.places['SHOVEL'].x,10495)
        self.assertEqual(collection.places['SHOVEL'].y,13511)


    def test_sympy_solver_on_example(self):
        
        collection = sh.PlaceCollection("test_input.txt")
        shovel = collection.places['SHOVEL']
        definitions = collection.get_all_related_definitions(shovel)
        solver = sh.SympySolver(definitions)

        self.assertTrue(len(solver.equations),len(definitions))
        solver.solve()

        self.assertTrue(shovel.solved)
        self.assertEqual(shovel.x,10185)
        self.assertEqual(shovel.y,13797)

    def test_sympy_solver_on_input(self):
        
        collection = sh.PlaceCollection("input.txt")
        shovel = collection.places['SHOVEL']
        definitions = collection.get_all_related_definitions(shovel)
        solver = sh.SympySolver(definitions)

        self.assertTrue(len(solver.equations),len(definitions))
        solver.solve()

        self.assertTrue(shovel.solved)
        self.assertEqual(shovel.x,10495)
        self.assertEqual(shovel.y,13511)