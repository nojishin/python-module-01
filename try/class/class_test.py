class Test:
    def __init__(self, num):
        self.num = num

    def test_print(self):
        print("this is test", self.num)

    def __del__(self):
        print("del called")


class Test2(Test):
    def __init__(self, num, str: str):
        self.num = num
        self.str = str

    def test_print2(self):
        print("test 2", self.num, self.str)


test = Test(123)

test.test_print()
del test


test = Test(1394)
test.test_print()

print("*********************")

test2 = Test2(111, "hello")

test2.test_print()
test2.test_print2()
