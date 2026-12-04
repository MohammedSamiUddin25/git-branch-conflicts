numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11,12, 13, 14, 15, 16, 17, 18, 19, 20]

# Get the squares of all even numbers
even_squares = [n ** 10 for n in numbers if n % 2 == 0]

print(even_squares)  # Output: [4, 16, 36, 64, 100]
