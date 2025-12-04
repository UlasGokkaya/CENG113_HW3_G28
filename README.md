# CENG 113 - Homework #3: Astra Academy Exploration Report
**Course:** CENG 113 - Programming Basics (2025-2026 Fall) 

**Project:** Data Analysis for Astra Academy of Exploration

## 📌 Project Description
This project is a Python-based data processing tool developed for the **Astra Academy of Exploration**. The program reads raw text files containing unstructured expedition data (inventory items and student records), cleans the data, performs statistical analysis, and generates a formatted **Exploration Report**.

## 🚀 Features
- **Data Cleaning:** Parses raw text files, removes unnecessary characters (e.g., `*`, `;`, `score=`), and standardizes formats (Title Case for names).
- **Inventory Analysis:** Calculates the total number of valid items, total weight, and identifies the heaviest item.
- **Student Performance Analysis:** Computes the average score, counts passing students (score ≥ 60), identifies the top-performing student, and calculates house distributions.
- **Formatted Reporting:** Displays the results in a human-readable, structured report format.

## ⚠️ Constraints & Implementation Details
As per the assignment requirements, this project was implemented **without** using advanced Python features to demonstrate fundamental programming logic.

- **No Built-in Functions:** Functions like `sum()`, `min()`, `max()`, `any()`, `all()` were **not used**. All calculations are performed using loops and conditionals.
- **No Imported Modules:** No external libraries (like `pandas` or `csv`) or standard modules (like `math`) were used.
- **No List Comprehensions:** All lists are built using standard `for` loops.

## 📂 File Structure
```text
CENG113_HW3_G28/
├── src/                   # Source code and data files
│   ├── g28_hw3.py         # Main Python script
│   ├── inventory_data.txt # Raw inventory data file
│   └── students_data.txt  # Raw student records file
└── README.md              # Project documentation