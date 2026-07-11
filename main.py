def jumlahkan (num1: int, num2: int = 10):
    return num1 + num2

class Angka:
    def __init__(self, number: int):
        self.number = number

    def add_new(self, other_num: int):
        self.number = jumlahkan(self.number, other_num)
