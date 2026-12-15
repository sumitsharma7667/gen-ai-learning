
'''
with open("example.txt", 'r') as file:
    content = file.read()
    print(content)

with open("example.txt", 'a') as file:
    file.write("\n This is a new line.")   


with open("example.txt", 'r') as filee:  # Close the file after writing
    content = filee.read()
    print(content)
'''

'''
##writing multiple lines to a file
with open("example.txt", 'a') as file:
    lines = ["This is line 1.", "This is line 2.", "This is line 3."]
    file.write("\n".join(lines))  
'''
'''
## writing to a binary file
data=b"Hello, this is binary data."
with open("binary_file.bin", 'wb') as file:
    file.write(data)
'''

'''
## write and read the lines
with open("example.txt", 'w+') as file:
    lines = ["This is line 10 \n.", "This is line 2 \n.", "This is line 3."]
    file.writelines(lines)  
    file.seek(0)  # Move the file pointer to the beginning of the file
    content = file.read()
    print(content)
    '''


## new directory creation
import os
new_dir = "package"

if not os.path.exists(new_dir):
    os.makedirs(new_dir)
    print(f"Directory '{new_dir}' created.")
else:
    print(f"Directory '{new_dir}' already exists.")