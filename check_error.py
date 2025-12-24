try:
    None()
except TypeError as e:
    print(f"None(): {e}")

try:
    x = None
    x(1, 2)
except TypeError as e:
    print(f"x(1, 2) where x is None: {e}")

class A:
    def __init__(self):
        pass

try:
    A(None)
except TypeError as e:
    print(f"A(None): {e}")
