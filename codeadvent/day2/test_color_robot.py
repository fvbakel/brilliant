import unittest
import color_robot as cr

class TestColorRobot(unittest.TestCase):

    def test_calculate(self):
        robot = cr.ColorRobot()
        self.assertEqual(robot.calculate_distance(instructions="obbvb"),16)

        self.assertEqual(robot.calculate_distance(instructions="roygbv"),11)

        self.assertEqual(robot.calculate_distance(instructions="vbgyor"),30)

        self.assertEqual(robot.calculate_distance(instructions="vvvvvv"),35)


