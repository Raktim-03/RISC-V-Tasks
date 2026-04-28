# RISC-V Extension Analysis

## Description
This project analyzes RISC-V instruction extensions using the `instr_dict.json` dataset and cross-references them with the official RISC-V ISA manual.

In Tier 1, instructions are grouped based on their extension tags, and a summary table is generated showing each extension, the number of instructions it contains, and a sample instruction. The program also identifies instructions that belong to multiple extensions.

In Tier 2, extension names extracted from the JSON dataset are compared with those found in the ISA manual source files. This comparison highlights differences between implementation and documentation.

---
## Project Structure
````
RISC-V/
└── Tasks/
   ├── data/
   │   └── instr_dict.json
   │
   ├── docs/
   │   ├── Cover_Letter.docx
   │   ├── Parsing through instructions.docx
   │   ├── RISC-V Mentorship Coding Challenge_ RISC-V Instruction Set Explorers.docx
   │
   ├── riscv-isa-manual/
   │   └── src/                (cloned ISA manual files)
   │
   ├── src/
   │   ├── T1_instruction_set_parsing.py           
   │   ├── T2_cross_ref_isa_manual.py
   │
   ├── tests/
   │   └── test_logic.py
   │
   ├── README.md
   ├── Three_tasks.docx
````
---
## Features
- Group instructions by extension (Tier 1)
- Detect instructions belonging to multiple extensions
- Extract extension names from ISA manual using regex
- Cross-reference JSON data with ISA manual (Tier 2)
- Generate summary report of matches and differences

---

## Prerequisites
- Python 3.x installed
- Git installed

---

## Setup Instructions

### 1. Clone the repository
- git clone https://github.com/Raktim-03/RISC-V-Tasks.git

### 2. Navigate to the project directory
- cd Tasks

### 3. Clone the RISC-V ISA manual (required for Tier 2)
- git clone https://github.com/riscv/riscv-isa-manual.git

### 4. Run Tier 1 (Instruction Parsing)
- python src/T1_instruction_set_parsing.py

### 5. Run Tier 2 (Cross Reference with ISA Manual)
- python src/T2_cross_ref_isa_manual.py

---

## Example Output

### 1. Tier 1 - Instruction Grouping
```text
rv_i     | 47 instructions | e.g. ADD
rv_m     | 8 instructions  | e.g. MUL
rv_zba   | 4 instructions  | e.g. SH1ADD
rv_zicsr | 6 instructions  | e.g. CSRRW
```

### Multi-extension Instructions
````
csrrw → rv_i, rv_zicsr
csrrs → rv_i, rv_zicsr
````
### 2. Tier 2 - Cross Reference Report
````
Matched: 42

Only in JSON (3):
['zba', 'zbb', 'zbs']

Only in Manual (5):
['zmmul', 'zfh', 'zfinx']
````
----