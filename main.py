from mean_var_std import calculate

# Test with 9 numbers
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8]

try:
    result = calculate(numbers)
    print("Calculations for the 3x3 matrix:")
    for key, value in result.items():
        print(f"{key}: {value}")
except ValueError as e:
    print(e)
