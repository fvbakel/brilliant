import unittest
import fancy_microwave as fm

class TestMicrowave(unittest.TestCase):

    def test_basic_functions(self):
        microwave = fm.Microwave()

        self.assertEqual(microwave.current_display,0)
        microwave.append(3)
        self.assertEqual(microwave.current_display,3)
        microwave.append(3)
        self.assertEqual(microwave.current_display,33)

        microwave.reset()
        self.assertEqual(microwave.current_display,0)
        microwave.multiply(11)
        self.assertEqual(microwave.current_display,0)

        microwave.current_display = 123
        microwave.multiply(11)
        self.assertEqual(microwave.current_display,1353)

        microwave.current_display = 118
        microwave.devide(7)
        self.assertEqual(microwave.current_display,16)
        microwave.devide(7)
        self.assertEqual(microwave.current_display,2)

        microwave.current_display = 101
        microwave.replace("1","8")
        self.assertEqual(microwave.current_display,808)

        microwave.current_display = 101
        microwave.replace(1,8)
        self.assertEqual(microwave.current_display,808)

        microwave.current_display = 123
        microwave.oct()
        self.assertEqual(microwave.current_display,173)
        microwave.oct()
        self.assertEqual(microwave.current_display,255)

        microwave.current_display = 26
        microwave.bksp()
        self.assertEqual(microwave.current_display,2)
        microwave.bksp()
        self.assertEqual(microwave.current_display,0)
        microwave.bksp()
        self.assertEqual(microwave.current_display,0)

    def test_buttons(self):
        microwave = fm.Microwave()

        self.assertEqual(microwave.current_display,0)
        microwave.press_button('[3]')
        self.assertEqual(microwave.current_display,3)
        microwave.press_button('[3]')
        self.assertEqual(microwave.current_display,33)

        microwave.reset()
        self.assertEqual(microwave.current_display,0)
        microwave.press_button('[*11]')
        self.assertEqual(microwave.current_display,0)

        microwave.current_display = 123
        microwave.press_button('[*11]')
        self.assertEqual(microwave.current_display,1353)

        microwave.current_display = 118
        microwave.press_button('[/7]')
        self.assertEqual(microwave.current_display,16)
        microwave.press_button('[/7]')
        self.assertEqual(microwave.current_display,2)

        microwave.current_display = 101
        microwave.press_button('[1->8]')
        self.assertEqual(microwave.current_display,808)

        microwave.current_display = 101
        microwave.press_button('[1->8]')
        self.assertEqual(microwave.current_display,808)

        microwave.current_display = 123
        microwave.press_button('[oct]')
        self.assertEqual(microwave.current_display,173)
        microwave.press_button('[oct]')
        self.assertEqual(microwave.current_display,255)

        microwave.current_display = 26
        microwave.press_button('[bksp]')
        self.assertEqual(microwave.current_display,2)
        microwave.press_button('[bksp]')
        self.assertEqual(microwave.current_display,0)
        microwave.press_button('[bksp]')
        self.assertEqual(microwave.current_display,0)

        microwave.current_display = 9
        microwave.press_button('[/2]')
        self.assertEqual(microwave.current_display,4)
