# Regex Data Extraction Project

Author: UN-Bonasse

## Project Description

This project uses Regular Expressions (Regex) to extract useful
information from raw and unstructured text data.

It also checks for unsafe input and protects sensitive information
such as credit card numbers.

## Extracted Data Types

- Email addresses
- Website URLs
- Phone numbers
- Credit card numbers

## Security Features

- Detects script tags and SQL-like commands
- Warns about suspicious input
- Masks credit card numbers before saving

## Project Structure

alu_regex-data-extraction-UN-Bonasse/
- main.py
- sample_input.txt
- sample_output.json
- README.md

## How to Run the Program

Make sure Python is installed.

Open a terminal inside the project folder and run:

python main.py

## Output

The extracted data is printed on the screen and saved in
sample_output.json format.
