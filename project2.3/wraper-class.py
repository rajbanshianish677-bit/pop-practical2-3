class Wrapper:
    def __init__(self, value):
        self.value = value

    def map(self, func):
        return Wrapper(func(self.value))

    def __repr__(self):
        return f"Wrapper({self.value})"

# Execution
x = Wrapper(39)
y = x.map(lambda val: val + 3)

print(f"x: {x}")
print(f"y: {y}")