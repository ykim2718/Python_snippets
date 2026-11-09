"""
y, 2026.11.12
python class - classmethod call on class.py
"""


class Klass:
    def __init__(self):
        self.val = 0

    @classmethod
    def class_method(self):
        pass

    def non_class_method(self):
        pass


Klass().class_method()
Klass().non_class_method()
Klass.class_method()
Klass.non_class_method()  # TypeError: C.from_row() missing 1 required positional argument: 'row'
