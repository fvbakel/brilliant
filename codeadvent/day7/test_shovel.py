import unittest
import shovel as sh

class TestPlaces(unittest.TestCase):

    def test_example_places(self):
        collection = sh.PlaceCollection("test_input.txt")
        self.assertEqual(collection.places['A'].definition,"at 10606,13707")
        self.assertTrue(collection.places['A'].solved)
        self.assertEqual(collection.places['A'].type,sh.DefinitionType.AT)
        self.assertEqual(collection.places['A'].x,10606)
        self.assertEqual(collection.places['A'].y,13707)

        self.assertEqual(collection.places['B'].type,sh.DefinitionType.FROM)
        self.assertFalse(collection.places['B'].solved)
        self.assertEqual(len(collection.places['B'].depends_on),1)
        self.assertEqual(collection.places['B'].delta_x,17)
        self.assertEqual(collection.places['B'].delta_y,-161)

        self.assertEqual(collection.places['SHOVEL'].type,sh.DefinitionType.BETWEEN)
        self.assertFalse(collection.places['SHOVEL'].solved)
        self.assertEqual(len(collection.places['SHOVEL'].depends_on),2)
        self.assertEqual(collection.places['SHOVEL'].delta_x,sh.UNKOWN)
        self.assertEqual(collection.places['SHOVEL'].delta_y,sh.UNKOWN)
        self.assertEqual(collection.places['SHOVEL'].x,sh.UNKOWN)
        self.assertEqual(collection.places['SHOVEL'].y,sh.UNKOWN)


        self.assertEqual(collection.places['X'].type,sh.DefinitionType.UNKOWN)
        self.assertEqual(collection.places['Q'].type,sh.DefinitionType.BETWEEN)

    def test_places_input(self):
        collection = sh.PlaceCollection("input.txt")

        # WJG is at 14361,13845
        self.assertEqual(collection.places['WJG'].definition,"at 14361,13845")
        self.assertTrue(collection.places['WJG'].solved)
        self.assertEqual(collection.places['WJG'].type,sh.DefinitionType.AT)
        self.assertEqual(collection.places['WJG'].x,14361)
        self.assertEqual(collection.places['WJG'].y,13845)