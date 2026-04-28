import json
import os
import re

base_dir = os.path.dirname(__file__)
file_path = os.path.join(base_dir, '..', 'data', 'instr_dict.json')
with open(file_path, "r") as f:
    data = json.load(f)

json_ext = set()

for name, details in data.items():
    for tag in details["extension"]:
        normalized_tag = tag.replace("rv_","").lower()
        json_ext.add(normalized_tag)

print("JSON Extensions:\n", sorted(json_ext))

manual_ext = set()
manual_path = os.path.join(base_dir, '..', 'riscv-isa-manual', 'src')

pattern = r'\bZ[a-zA-Z]+\b|\b[A-Z]\b'

for root, dirs,files in os.walk(manual_path):
    for file in files:
        if file.endswith('.adoc'):
            file_full_path = os.path.join(root, file)

            with open(file_full_path,'r', encoding='utf-8') as f:
                text = f.read()

                matches = re.findall(pattern, text)
                for m in matches:
                    manual_ext.add(m.lower())

print("\n Manual Extensions:\n",sorted(manual_ext))

matched = json_ext & manual_ext
json_only = json_ext - manual_ext
manual_only = manual_ext - json_ext

print("\n---Cross Refernce Results---\n")
print(f'Matched :{len(matched)}')

print(f'\nOnly in JSON : ({len(json_only)}):')
print(json_only)

print(f'\nOnly in Manual : ({len(manual_only)}):')
print(manual_only)
