# Function: λx. x * 2
func = lambda x: x * 2

# Beta reduction: (λx. x * 2) 10 -> 10 * 2
result = func(10) 

print(f"Result of Beta Reduction: {result}")