def calculate_average(numbers):
    if not numbers:
        return 0
    
    # Get the sum of the list
    total_sum = sum(numbers)
    
    # Divide it by its length
    average = total_sum / len(numbers)
    
    return average
my_list = [15, 26, 30, 42, 57]
print(f"The average is: {calculate_average(my_list)}")