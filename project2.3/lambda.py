# Lambda expression: λx. λy. x + y
add_two = lambda x, y: x + y

# Reduction: ((λx. λy. x + y) 10) 20 -> (λy. 10 + y) 20 -> 10 + 20
result = add_two(10, 20)

print(f"Applied result: {result}")