import csv
import os

class SQLEngine:
    """In-memory SQL query execution engine"""
    
    def __init__(self):
        self.tables = {}  # Store loaded tables
    
    def load_csv(self, filepath):
        """
        Load CSV file into memory
        
        Args:
            filepath: Path to CSV file
            
        Returns:
            str: Table name (filename without extension)
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")
        
        table_name = os.path.splitext(os.path.basename(filepath))[0]
        
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self.tables[table_name] = list(reader)
        
        if not self.tables[table_name]:
            raise ValueError(f"CSV file is empty: {filepath}")
        
        print(f"Loaded table '{table_name}' with {len(self.tables[table_name])} rows")
        return table_name
    
    def execute(self, parsed_query):
        """
        Execute parsed query
        
        Args:
            parsed_query: Dictionary from SQLParser.parse()
            
        Returns:
            list: Query results
        """
        table_name = parsed_query['from_table']
        
        # Check if table exists
        if table_name not in self.tables:
            raise ValueError(f"Table '{table_name}' not found. Please load it first using LOAD command.")
        
        data = self.tables[table_name]
        
        # Step 1: Apply WHERE filter
        if parsed_query['where_clause']:
            data = self._apply_where(data, parsed_query['where_clause'])
        
        # Step 2: Apply aggregation
        if parsed_query['aggregate']:
            return self._apply_aggregate(data, parsed_query['aggregate'])
        
        # Step 3: Apply SELECT projection
        return self._apply_select(data, parsed_query['select_cols'])
    
    def _apply_where(self, data, where_clause):
        """Filter rows based on WHERE clause"""
        col = where_clause['col']
        op = where_clause['op']
        val = where_clause['val']
        
        # Check if column exists
        if data and col not in data[0]:
            raise ValueError(f"Column '{col}' does not exist in table")
        
        filtered = []
        for row in data:
            row_val = row[col]
            
            # Try to convert row value to same type as comparison value
            try:
                if isinstance(val, int):
                    row_val = int(row_val)
                elif isinstance(val, float):
                    row_val = float(row_val)
            except (ValueError, TypeError):
                pass  # Keep as string
            
            # Apply comparison
            if op == '=' and row_val == val:
                filtered.append(row)
            elif op == '!=' and row_val != val:
                filtered.append(row)
            elif op == '>' and row_val > val:
                filtered.append(row)
            elif op == '<' and row_val < val:
                filtered.append(row)
            elif op == '>=' and row_val >= val:
                filtered.append(row)
            elif op == '<=' and row_val <= val:
                filtered.append(row)
        
        return filtered
    
    def _apply_aggregate(self, data, aggregate):
        """Apply aggregate function"""
        func = aggregate['func']
        col = aggregate['col']
        
        if func == 'COUNT':
            if col == '*':
                return [{'COUNT(*)': len(data)}]
            else:
                # Check if column exists
                if data and col not in data[0]:
                    raise ValueError(f"Column '{col}' does not exist in table")
                
                # Count non-null/non-empty values
                count = sum(1 for row in data if row.get(col))
                return [{f'COUNT({col})': count}]
        
        raise ValueError(f"Unsupported aggregate function: {func}")
    
    def _apply_select(self, data, select_cols):
        """Apply column projection"""
        if not data:
            return []
        
        if select_cols == ['*']:
            return data
        
        # Check if all columns exist
        available_cols = data[0].keys()
        for col in select_cols:
            if col not in available_cols:
                raise ValueError(f"Column '{col}' does not exist in table")
        
        # Project only selected columns
        result = []
        for row in data:
            projected_row = {col: row[col] for col in select_cols}
            result.append(projected_row)
        
        return result
