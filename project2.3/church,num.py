ZERO = lambda f: lambda x: x
ONE  = lambda f: lambda x: f(x)
TWO  = lambda f: lambda x: f(f(x))

# Helper to convert to integer
to_int = lambda n: n(lambda x: x + 1)(0)

print(f"Church 0: {to_int(ZERO)}")
print(f"Church 1: {to_int(ONE)}")
print(f"Church 2: {to_int(TWO)}")