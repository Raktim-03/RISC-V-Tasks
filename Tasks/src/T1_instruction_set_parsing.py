import json
import os

# Loading the instruction set from the JSON file
base_dir = os.path.dirname(__file__)
file_path = os.path.join(base_dir, '..', 'data', 'instr_dict.json')

with open(file_path, "r") as f:
    data = json.load(f)

print(type(data))
print(len(data))

#Accessing the first key in the dictionary
first_key = list(data.keys())[0]
print("instruction name : ", first_key)
print(data[first_key])

tag_to_instruction = {}
multiple_ext = []
#to loop through the dictionary and print the instruction name and it's extension
for name, details in data.items():
    tags = details["extension"]

    #for multiple extensions
    if len(tags)>1:
            multiple_ext.append((name, tags))

    for tag in tags:
        if tag not in tag_to_instruction:
            tag_to_instruction[tag]=[]                  #creating a new tag if not shown before
        tag_to_instruction[tag].append(name)

for tag, instructions in tag_to_instruction.items():
    count = len(instructions)       
    example = instructions[0]       
    
    print(f"{tag} | {count} instructions | e.g.{example}")

print("\nInstructions with multiple extensions:")
for name, tags in multiple_ext:
    print(f"{name} | {', '.join(tags)}")
