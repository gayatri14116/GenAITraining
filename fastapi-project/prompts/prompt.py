CHAIN_OF_THOUGHT_PROMPT = """Write a program for factorial of a number in Python.
Use chain of thought process to break down the solution into smaller steps.
Provide only the code as the final answer.
Steps:
1. Define a function that takes a number as input.  
2. Initialize a variable to store the result, starting with 1.
3. Use a loop to multiply the result variable by each integer from 1 to the input number.
4. Return the result variable.async def read_root():
    return {"message": "Hello from fastapi-project"}"


FEW_SHOT_PROMPT = """Write a program for factorial of a number in Python.
Use few shot learning to provide examples of input and output.
Provide only the code as the final answer.  
Examples:
Input: 5
Output:
```python   
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

ZERO_SHOT_PROMPT = """Write a program for factorial of a number in Python.
Provide only the code as the final answer.
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
```
Input: 7        