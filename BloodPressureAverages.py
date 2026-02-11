#Eva Valdez
#COP 1000



# Prompt the user to enter three blood sugar level readings
reading1 = int(input("Enter the first blood sugar level reading: "))
reading2 = int(input("Enter the second blood sugar level reading: "))
reading3 = int(input("Enter the third blood sugar level reading: "))

# Initialize boolean variables to track which readings to use
use_reading1 = use_reading2 = use_reading3 = True

# Identify the highest reading and exclude it using nested decisions
if reading1 >= reading2:
    if reading1 >= reading3:
        # reading1 is the highest
        use_reading1 = False
    else:
        # reading3 is the highest
        use_reading3 = False
else:
    if reading2 >= reading3:
        # reading2 is the highest
        use_reading2 = False
    else:
        # reading3 is the highest
        use_reading3 = False

# Calculate the average of the two lowest readings using nested decisions
if use_reading1 and use_reading2:
    average = (sum_two_lowest := (reading1 + reading2)) / 2
elif use_reading1 and use_reading3:
    average = (sum_two_lowest := (reading1 + reading3)) / 2
else:
    average = (sum_two_lowest := (reading2 + reading3)) / 2

# Print the average of the two lowest readings
print(f"The average of the two lowest readings is: {average}")
