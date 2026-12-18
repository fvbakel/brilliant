

class Microwave():

    def __init__(self):
        self.current_display = 0

    def reset(self):
        self.current_display = 0

    def append(self,value:int):
        if self.current_display == 0:
            self.current_display = value
        else:
            new_value = f"{self.current_display}{value}"
            self.current_display = int(new_value)

    def multiply(self,value:int):
        self.current_display = self.current_display * value

    def devide(self,value:int):
        self.current_display = self.current_display // value

    def replace(self,old:str,new:str):
        new_value = str(self.current_display).replace(old,new)
        self.current_display = int(new_value)

    def oct(self):
        oct_value = str(oct(self.current_display))
        self.current_display = int(oct_value[2:])

    def bksp(self):
        str_value = str(self.current_display)
        new_value = str_value[:-1]
        if new_value == "":
            self.current_display = 0
        else:
            self.current_display = int(new_value)