import unittest
import word_pass as wp

class TestWordPass(unittest.TestCase):

    def test_example(self):
        wordpass = wp.WordPass('abcde',60,8)
        wordpass.make_pass_string()

        self.assertEqual(wordpass.pass_string,"abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc")
        self.assertEqual(wordpass.get_password(),"dceacbed")
