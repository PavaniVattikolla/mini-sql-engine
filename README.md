# Mini SQL Database Engine

A simplified, in-memory SQL query engine built from scratch in Python. This project demonstrates the core principles of how databases process queries by implementing a parser and execution engine for basic SQL operations.

## Features

- Load data from CSV files into memory
- Parse and execute SQL queries
- Support for SELECT, FROM, WHERE, and COUNT operations
- Interactive command-line interface (REPL)
- Comprehensive error handling

## Supported SQL Grammar

### SELECT Statement
SELECT * FROM table
SELECT column1, column2 FROM table
SELECT COUNT(*) FROM table
SELECT COUNT(column_name) FROM table
 
### WHERE Clause
SELECT * FROM table WHERE column = 'value'
SELECT * FROM table WHERE column != 'value'
SELECT * FROM table WHERE column > 100
SELECT * FROM table WHERE column < 100
SELECT * FROM table WHERE column >= 100
SELECT * FROM table WHERE column <= 100


### Supported Operators
- `=` : Equal to
- `!=` : Not equal to
- `>` : Greater than
- `<` : Less than
- `>=` : Greater than or equal to
- `<=` : Less than or equal to

### Limitations
- Only single WHERE conditions are supported (no AND/OR)
- String values in WHERE clause must be enclosed in single quotes
- Table name is derived from the CSV filename (without .csv extension)

## Installation

1. Clone this repository: --------------------------------------------
git clone <your-repo-url>
cd mini-sql-engine


2. Install required dependencies:
pip install faker


(Note: Python's `csv` module is built-in, no installation needed)

## Setup

### Generate Sample Data
Run the data generator to create sample CSV files for testing:

python generate_sample_data.py


This will create:
- `employees.csv` - Sample employee data with 50 rows
- `products.csv` - Sample product data with 30 rows

## Usage

### Starting the SQL Engine

Run the CLI application:

python cli.py


### Loading Data

When prompted, provide the path to your CSV file:

Enter CSV file path: employees.csv

### Running Queries

Enter SQL queries at the prompt. Examples:

Select all columns
sql> SELECT * FROM employees

Select specific columns
sql> SELECT name, age, salary FROM employees

Filter with WHERE clause
sql> SELECT * FROM employees WHERE age > 30
sql> SELECT name, department FROM employees WHERE country = 'USA'
Count rows
sql> SELECT COUNT(*) FROM employees
sql> SELECT COUNT(name) FROM employees WHERE department = 'Engineering'


### Exiting

Type `exit` or `quit` to close the application.

## Project Structure

mini-sql-engine/
│
├── parser.py # SQL query parser
├── engine.py # Query execution engine
├── cli.py # Command-line interface (REPL)
├── generate_sample_data.py # Sample data generator
├── README.md # This file
├── .gitignore # Git ignore file
│
└── Sample CSV files (generated):
├── employees.csv
└── products.csv

## Examples

### Example 1: Select All Data
sql> SELECT * FROM employees

Output: All rows and columns from the employees table

### Example 2: Filter by Condition
sql> SELECT name, salary FROM employees WHERE salary >= 80000
Output: Names and salaries of employees earning $80,000 or more

### Example 3: Count Aggregation
sql> SELECT COUNT(*) FROM employees WHERE department = 'Engineering'
Output: Number of employees in Engineering department

## Error Handling

The engine provides clear error messages for:
- Invalid SQL syntax
- Non-existent columns
- Missing CSV files
- Type mismatches in WHERE conditions
- Unsupported SQL operations

## Technical Details

### Data Structure
- Data is stored in memory as a list of dictionaries
- Each dictionary represents a row with column names as keys

### Parser Implementation
- Simple string-based parser using keyword identification
- Returns structured dictionary with query components

### Execution Flow
1. Parse SQL query string
2. Load data from CSV (FROM clause)
3. Apply filtering (WHERE clause)
4. Apply aggregation (COUNT)
5. Apply projection (SELECT columns)
6. Format and display results

## Future Enhancements

Potential improvements for advanced versions:
- Support for multiple WHERE conditions (AND/OR)
- JOIN operations between tables
- Additional aggregate functions (SUM, AVG, MIN, MAX)
- ORDER BY and LIMIT clauses
- INSERT, UPDATE, DELETE operations
- Data persistence

## Requirements

- Python 3.7+
- faker library (for sample data generation)

## Author

Created as part of the Partnr Network Global Placement Program

## License

This project is for educational purposes.

3. .gitignore

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
ENV/
env/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# CSV Data Files
*.csv

# Logs
*.log

# Testing
.pytest_cache/
.coverage
htmlcov/

# Environment variables
.env
