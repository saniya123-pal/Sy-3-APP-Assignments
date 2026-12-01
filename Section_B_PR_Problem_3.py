# Read data from input file
with open("input.txt", "r") as file:
    data = file.readlines()

# Count total number of lines
total_lines = len(data)
print("Total number of lines:", total_lines)

# Extract first two lines
first_two_lines = data[:2]

# Write extracted lines into a new file
with open("output.txt", "w") as file:
    file.writelines(first_two_lines)

print("First two lines:")
for line in first_two_lines:
    print(line, end="")

print("\nData written successfully to output.txt")
