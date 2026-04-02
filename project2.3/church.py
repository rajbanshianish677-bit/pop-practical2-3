# Church Booleans
TRUE = lambda x: lambda y: x
FALSE = lambda x: lambda y: y

# Conditional: IF cond THEN 'Yes' ELSE 'No'
cond_result = TRUE("Yes")("No")

print(f"Church TRUE result: {cond_result}")