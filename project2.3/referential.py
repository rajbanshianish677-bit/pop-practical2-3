def multiply(a, b):
    return a * b

# multiply(4, 5) is referentially transparent because it can 
# always be replaced by 20.
result = multiply(4, 5) + 10 
transparent_result = 20 + 10

print(f"Are they equal? {result == transparent_result}")