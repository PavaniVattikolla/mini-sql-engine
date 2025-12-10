import re

class SQLParser:
    """Parser for a subset of SQL grammar"""
    
    def parse(self, query):
        """
        Parse SQL query and return structured dictionary
        
        Supported grammar:
        - SELECT * FROM table
        - SELECT col1, col2 FROM table
        - SELECT * FROM table WHERE col = value
        - SELECT COUNT(*) FROM table
        - SELECT COUNT(column) FROM table WHERE condition
        
        Returns:
            dict: {
                'select_cols': list of columns or ['*'],
                'from_table': table name,
                'where_clause': {'col': str, 'op': str, 'val': value} or None,
                'aggregate': {'func': 'COUNT', 'col': str} or None
            }
        """
        query = query.strip()
        
        if not query:
            raise ValueError("Empty query")
        
        # Convert to uppercase for keyword matching, but preserve original for column names
        query_upper = query.upper()
        
        # Check for required keywords
        if 'SELECT' not in query_upper:
            raise ValueError("Query must contain SELECT clause")
        if 'FROM' not in query_upper:
            raise ValueError("Query must contain FROM clause")
        
        result = {
            'select_cols': [],
            'from_table': None,
            'where_clause': None,
            'aggregate': None
        }
        
        # Extract SELECT clause
        select_match = re.search(r'SELECT\s+(.+?)\s+FROM', query, re.IGNORECASE)
        if not select_match:
            raise ValueError("Invalid SELECT clause")
        
        select_part = select_match.group(1).strip()
        
        # Check for aggregate functions
        count_match = re.search(r'COUNT\s*\(\s*(.+?)\s*\)', select_part, re.IGNORECASE)
        if count_match:
            count_col = count_match.group(1).strip()
            result['aggregate'] = {'func': 'COUNT', 'col': count_col}
            result['select_cols'] = ['*']  # Aggregates return single value
        elif select_part == '*':
            result['select_cols'] = ['*']
        else:
            # Split by comma and strip whitespace
            cols = [col.strip() for col in select_part.split(',')]
            result['select_cols'] = cols
        
        # Extract FROM clause
        from_match = re.search(r'FROM\s+(\w+)', query, re.IGNORECASE)
        if not from_match:
            raise ValueError("Invalid FROM clause")
        
        result['from_table'] = from_match.group(1).strip()
        
        # Extract WHERE clause (optional)
        where_match = re.search(r'WHERE\s+(.+)', query, re.IGNORECASE)
        if where_match:
            where_part = where_match.group(1).strip()
            result['where_clause'] = self._parse_where_clause(where_part)
        
        return result
    
    def _parse_where_clause(self, where_str):
        """Parse WHERE clause into structured format"""
        # Support operators: =, !=, >, <, >=, <=
        operators = ['>=', '<=', '!=', '=', '>', '<']
        
        for op in operators:
            if op in where_str:
                parts = where_str.split(op, 1)
                if len(parts) == 2:
                    col = parts[0].strip()
                    val = parts[1].strip()
                    
                    # Remove quotes from string values
                    if (val.startswith("'") and val.endswith("'")) or \
                       (val.startswith('"') and val.endswith('"')):
                        val = val[1:-1]
                    else:
                        # Try to convert to number
                        try:
                            if '.' in val:
                                val = float(val)
                            else:
                                val = int(val)
                        except ValueError:
                            pass  # Keep as string
                    
                    return {'col': col, 'op': op, 'val': val}
        
        raise ValueError(f"Invalid WHERE clause: {where_str}")
