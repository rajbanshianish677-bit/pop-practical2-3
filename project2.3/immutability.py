my_tuple = (1, 2, 3)

try:
    my_tuple[0] = 10 # This will raise an error
except TypeError as e:
    print(f"Immutability Proof: {e}")