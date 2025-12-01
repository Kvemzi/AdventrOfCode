with open('input.csv', 'r') as file: # Open the file in read mode from given input
    lines = file.readlines() # Read all lines from the file
start = 50  # Initial position that wwas given in the task
counter = 0 # Counter for passing the start or end point, aka 0, where 100 equals 0, if over 100 goes minus 100, if less than 0 goes plus 100
for line in lines: # Loop through each line in the file
    line = line.strip() # Remove any leading/trailing whitespace characters
    if line[0] == 'R': # Check if the line starts with 'R' for right movement 
        start += int(line[1:]) # Increase the start position by the given number
    else: # Otherwise, it is a left movement
        start -= int(line[1:]) # Decrease the start position by the given number
    while start < 0: #Check if start is less than 0
        start = 100 + start # Adjust start by adding 100
        if start != 0: # If start is not equal to 0, increment the counter
            counter +=1     # Increment the counter for passing the start or end point
    while start > 100: # Check if start is greater than 100
        start = start - 100 # Adjust start by subtracting 100
        if start != 100: # If start is not equal to 100, increment the counter
            counter += 1 # Increment the counter for passing the start or end point
    if start == 0 or start == 100: # Check if start is exactly 0 or 100
        counter += 1 # Increment the counter for passing the start or end point
        if start == 100: # If start is 100, reset it to 0
            start = 0 # Reset start to 0
print(counter) # Print the final count of passing the start or end point
