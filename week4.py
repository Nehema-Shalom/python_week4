import os

# Ask the user for the filename
filename = input("Enter the filename: ")

# Check if the file exists before opening
if os.path.exists(filename):
    file = open(filename, "r")
    content = file.read()
    file.close()  
    # Modify the content
    modified_content = content.upper()

    # Write to a new file
    new_file = open("modified_" + filename, "w")
    new_file.write(modified_content)
    new_file.close() 
    print(" Modified file created successfully!")
else:
    print("File not found. Please check the name and try again.")
