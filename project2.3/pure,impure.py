# Pure Function: Only depends on arguments
def pure_add(a, b):
    return a + b

# Impure Function: Modifies global state
total = 0
def impure_add(a):
    global total
    total += a
    return total

print(f"Pure: {pure_add(5, 5)}")
print(f"Impure: {impure_add(5)}")