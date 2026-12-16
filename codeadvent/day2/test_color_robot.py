import unittest
import color_robot as cr

class TestColorRobot(unittest.TestCase):

    def test_calculate(self):
        robot = cr.ColorRobot()
        self.assertEqual(robot.calculate_distance(instructions="obbvb"),16)

        self.assertEqual(robot.calculate_distance(instructions="roygbv"),11)

        self.assertEqual(robot.calculate_distance(instructions="vbgyor"),30)

        self.assertEqual(robot.calculate_distance(instructions="vvvvvv"),35)

    def test_reorder_to_max_distance(self):
        robot = cr.ColorRobot()
        self.assertEqual(robot.reorder_to_max_distance(waypoints="vrvbvg"),"rvvvbg")

        new_order = robot.reorder_to_max_distance(waypoints="groovyyoyo")
        self.assertEqual(robot.calculate_distance(instructions=new_order),55)

        new_order = robot.reorder_to_max_distance(waypoints="roygbvroygbvroygbv")
        self.assertEqual(robot.calculate_distance(instructions=new_order),103)



