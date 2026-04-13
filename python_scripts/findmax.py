def find_max(numbers):
    # Assume the first number is the maximum
    current_max = numbers[0]
    
    # Loop through each number in the list
    for num in numbers:
        if num > current_max:
            current_max = num
    
    return current_max

#Test the function
print(find_max([5, 10, 15, 20, 2]))