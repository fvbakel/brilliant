import unittest
import word_pass as wp

class TestWordPass(unittest.TestCase):

    def test_example(self):
        wordpass = wp.WordPass('abcde',60,8)
        wordpass.make_pass_string()

        self.assertEqual(wordpass.pass_string,"abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc")
        self.assertEqual(wordpass.get_password(),"dceacbed")

    def test_example_offset(self):
        # with off_set 0 we should get the same as in the example
        wordpass = wp.WordPassOffset('abcde',60,8,0)
        print(wordpass.steps_needed)
        self.assertEqual(wordpass.size_needed,67)
        self.assertEqual(wordpass.steps_needed,11)
        wordpass.make_pass_string_start()
        self.assertEqual(wordpass.get_password(),"dceacbed")

        wordpass = wp.WordPassOffset('abcde',60,8,wp.OFFSET)
        print(wordpass.steps_needed)
        self.assertEqual(wordpass.steps_needed,14_142_136)
        wordpass.make_pass_string_start()
        self.assertEqual(wordpass.get_password(),"edebcaac")