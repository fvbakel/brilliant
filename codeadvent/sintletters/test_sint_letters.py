import unittest
import sint_letters as sl
import hashlib

class TestBaseMethods(unittest.TestCase):

    def test_get_letter(self):

        self.assertEqual(sl.get_letter(0),'A')
        self.assertEqual(sl.get_letter(1),'B')
        self.assertEqual(sl.get_letter(25),'Z')
        self.assertEqual(sl.get_letter(26),'A')

class TestWalker(unittest.TestCase):

    def test_example(self):

        walker = sl.Walker()

        walker.walk([3, -2, 0, 4])
        self.assertEqual(walker.get_result(),"DBCI")

    def test_part1(self):
        instructions = sl.instructions_from_file("part1.txt")

        walker = sl.Walker()
        walker.walk(instructions[0:32])
        result = walker.get_result()
        print(f"result={result}")
        sha256 = hashlib.sha256(result.encode('utf-8')).hexdigest()
        self.assertEqual(sha256,"4bb9ffe8928b3cfa913336b238fd210e824fde681c205d73e94a301f01f9bc80")


    def test_part2(self):
        instructions = sl.instructions_from_file("part1.txt")
        
        walker = sl.Walker()
        walker.walk(instructions)
        result = walker.get_result()
        print(f"result={result}")
        sha256 = hashlib.sha256(result.encode('utf-8')).hexdigest()
        self.assertEqual(sha256,"d93801e79cfa9bd23f0402a6cb475cecc7a5a2c3d8b256daf8227bff465fae26")

    def test_part3(self):
        instructions = sl.instructions_from_file("aoc-2026-pre-1-challenge-2.txt")
        
        walker = sl.Walker()
        walker.walk(instructions)
        result = walker.get_result()
        print(f"result={result}")
        sha256 = hashlib.sha256(result.encode('utf-8')).hexdigest()
        self.assertEqual(sha256,"78dd4357d2a9bf009290c5c318ce51217b25220cc50f2922ce6357358c1e727d")
