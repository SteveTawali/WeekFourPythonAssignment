# Simple File Handling Program

# Ask user for filename
filename = input("Enter filename: ")

try:
    # Read the file
    with open(filename, 'r') as file:
        content = file.read()
    
    # Modify content - add "MODIFIED: " to each line
    modified = "MODIFIED: " + content.replace('\n', '\nMODIFIED: ')
    
    # Write to new file
    new_filename = "new_" + filename
    with open(new_filename, 'w') as file:
        file.write(modified)
    
    print(f"Success! Created {new_filename}")

except FileNotFoundError:
    print("File not found!")
except Exception as e:
    print(f"Error: {e}")
