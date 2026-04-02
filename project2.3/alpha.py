# Original: λx. x + 1
original = lambda x: x + 1

# Alpha-reduced: λy. y + 1 (Identical meaning)
reduced = lambda y: y + 1

print(f"Original (5): {original(5)}")
print(f"Alpha Reduced (5): {reduced(5)}")