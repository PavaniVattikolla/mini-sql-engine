#!/usr/bin/env python3
"""
Mini SQL Database Engine - Command Line Interface

Usage: python cli.py
"""

from parser import SQLParser
from engine import SQLEngine

def print_results(results):
    """Pretty print query results"""
    if not results:
        print("No results found.")
        return
    
    # Get column names
    cols = list(results[0].keys())
    
    # Calculate column widths
    widths = {col: len(col) for col in cols}
    for row in results:
        for col in cols:
            widths[col] = max(widths[col], len(str(row[col])))
    
    # Print header
    header = " | ".join(col.ljust(widths[col]) for col in cols)
    print(header)
    print("-" * len(header))
    
    # Print rows
    for row in results:
        print(" | ".join(str(row[col]).ljust(widths[col]) for col in cols))
    
    print(f"\n{len(results)} row(s) returned.")

def print_help():
    """Print help message"""
    help_text = """
Mini SQL Database Engine - Help
================================

Commands:
  LOAD <filepath>     - Load a CSV file into memory
  SELECT ...          - Execute SQL query
  HELP                - Show this help message
  EXIT or QUIT        - Exit the program

Supported SQL Grammar:
  SELECT * FROM table
  SELECT col1, col2 FROM table
  SELECT * FROM table WHERE col = 'value'
  SELECT * FROM table WHERE col > 100
  SELECT COUNT(*) FROM table
  SELECT COUNT(col) FROM table WHERE condition

Supported WHERE operators: =, !=, >, <, >=, <=

Examples:
  LOAD employees.csv
  SELECT * FROM employees
  SELECT name, age FROM employees
  SELECT * FROM employees WHERE age > 30
  SELECT COUNT(*) FROM employees
  SELECT COUNT(name) FROM employees WHERE department = 'Engineering'
"""
    print(help_text)

def main():
    """Main CLI loop"""
    parser = SQLParser()
    engine = SQLEngine()
    
    print("=" * 60)
    print("Mini SQL Database Engine")
    print("Type HELP for available commands, EXIT to quit")
    print("=" * 60)
    print()
    
    while True:
        try:
            # Get user input
            query = input("sql> ").strip()
            
            if not query:
                continue
            
            query_upper = query.upper()
            
            # Handle special commands
            if query_upper in ['EXIT', 'QUIT']:
                print("Goodbye!")
                break
            
            if query_upper == 'HELP':
                print_help()
                continue
            
            # Handle LOAD command
            if query_upper.startswith('LOAD '):
                filepath = query[5:].strip()
                engine.load_csv(filepath)
                continue
            
            # Parse and execute SQL query
            parsed = parser.parse(query)
            results = engine.execute(parsed)
            print_results(results)
        
        except KeyboardInterrupt:
            print("\nUse EXIT or QUIT to exit.")
        except Exception as e:
            print(f"Error: {e}")
        
        print()  # Empty line for readability

if __name__ == "__main__":
    main()
