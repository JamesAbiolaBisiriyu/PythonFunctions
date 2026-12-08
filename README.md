# Simple Calculator Application

A beginner-friendly command-line calculator built with Python's standard library. The project lives in the `Python Functions` folder.

## Pseudocode

1. Start the calculator and show a welcome message.
2. Begin a calculation round.
3. Ask for the first number. If it is not a valid number, show a friendly message and ask again.
4. Ask for the second number. If it is not a valid number, show a friendly message and ask again.
5. Ask for an operator: `+`, `-`, `*`, or `/`.
6. If the operator is `+`, add the numbers. If it is `-`, subtract the second number from the first. If it is `*`, multiply the numbers.
7. If the operator is `/`, check whether the second number is zero. If it is zero, return a friendly division-by-zero message; otherwise, divide the first number by the second.
8. If the operator is not one of the four supported choices, return a friendly invalid-operator message.
9. Display the result, removing `.0` when the result is a whole number.
10. Ask whether the user wants to calculate again. If the answer is yes, return to step 3. Otherwise, show a goodbye message and stop.

## Features

- Addition, subtraction, multiplication, and division.
- Repeats calculations until the user chooses to quit.
- Keeps asking when a number input is invalid.
- Handles unsupported operators and division by zero without crashing.
- Displays whole-number results without a trailing `.0`.
- Uses only the Python standard library.

## How to Run

1. Open a terminal in the folder that contains `Python Functions`.
2. Enter the project folder:

   ```text
   cd "Python Functions"
   ```

3. Start the calculator:

   ```text
   python calculator.py
   ```

   On Mac or Linux, use `python3 calculator.py` if `python` does not start Python 3.

## The `calculator` Function

### Parameters

- `num1`: the first number in the calculation.
- `num2`: the second number in the calculation.

### Return Value

The function prompts for an operator and returns the numeric calculation result when the operator is supported. It returns a friendly string message if the operator is invalid or if division by zero is attempted. Whole-number results are displayed without `.0` by `main()`.

### Error Handling

- An operator other than `+`, `-`, `*`, or `/` returns a message listing the supported operators.
- Dividing by zero returns a message asking the user to try a different second number.

## Sample Run

```text
Welcome to the Simple Calculator!
Enter the first number: 12
Enter the second number: 4
Enter an operator (+, -, *, /): /
Result: 3
Would you like to calculate again? (yes/no): yes
Enter the first number: 5
Enter the second number: 2
Enter an operator (+, -, *, /): %
Result: Invalid operator '%'. Please choose +, -, *, or /.
Would you like to calculate again? (yes/no): yes
Enter the first number: 8
Enter the second number: 0
Enter an operator (+, -, *, /): /
Result: Cannot divide by zero. Please try a different second number.
Would you like to calculate again? (yes/no): no
Thanks for using the Simple Calculator. Goodbye!
```

## Author

James Abiola Bisiriyu - GOMYCODE Bootcamp Checkpoint.
