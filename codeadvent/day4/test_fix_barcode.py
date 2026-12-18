import unittest
import fix_barcode as fb

class TestFixBarCode(unittest.TestCase):

    def test_paterns(self):
        barcode = fb.FixBarcode("???")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())

        barcode = fb.FixBarcode("r??")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),1)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),1)

        barcode = fb.FixBarcode("?o")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),1)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),1)

        barcode = fb.FixBarcode("??b?????")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),1)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),1)

        barcode = fb.FixBarcode("???v??b?")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),2)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),2)

        barcode = fb.FixBarcode("ovr")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),3)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),3)

        #"y???r??"
        #"yryryry" wrong
        #"yrryrry" ok
        barcode = fb.FixBarcode("y???r??")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),3)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),3)

        #"0123456"
        #"b??vv??"
        #"bvbvbvb" bv    wrong
        #"bvvbvvb" bvv   wrong
        #"bvvvvbv" bvvvv ok
        barcode = fb.FixBarcode("b??vv??")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),5)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),5)

        barcode = fb.FixBarcode("?gro")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),3)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),3)

        barcode = fb.FixBarcode("yoggb")
        barcode.calculate_minimal_instruction()
        self.assertTrue(barcode.verify_current_instruction())
        self.assertEqual(barcode.get_min_instruction_size(),5)
        self.assertEqual(barcode.calculate_minimal_instruction_size(),5)
