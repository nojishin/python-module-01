import hello

print("hello.__name__ from import:", hello.__name__)

hello.func()

print("\n------__main___-------\n")

print("__name__:", __name__)

print("bool __name__:", __name__ == '__main__')