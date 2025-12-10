import csv
import random
from faker import Faker

fake = Faker()

def generate_employees_csv(filename='employees.csv', num_rows=50):
    """Generate a sample employees CSV file."""
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ['id', 'name', 'age', 'department', 'salary', 'country']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        
        writer.writeheader()
        
        departments = ['Engineering', 'Sales', 'Marketing', 'HR', 'Finance']
        countries = ['USA', 'UK', 'Canada', 'Germany', 'India']
        
        for i in range(1, num_rows + 1):
            writer.writerow({
                'id': i,
                'name': fake.name(),
                'age': random.randint(22, 65),
                'department': random.choice(departments),
                'salary': random.randint(30000, 150000),
                'country': random.choice(countries)
            })
    
    print(f"✓ Generated {filename} with {num_rows} rows")

def generate_products_csv(filename='products.csv', num_rows=30):
    """Generate a sample products CSV file."""
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ['product_id', 'product_name', 'category', 'price', 'stock']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        
        writer.writeheader()
        
        categories = ['Electronics', 'Clothing', 'Food', 'Books', 'Toys']
        
        for i in range(1, num_rows + 1):
            writer.writerow({
                'product_id': i,
                'product_name': fake.word().capitalize() + ' ' + fake.word().capitalize(),
                'category': random.choice(categories),
                'price': round(random.uniform(5.99, 999.99), 2),
                'stock': random.randint(0, 500)
            })
    
    print(f"✓ Generated {filename} with {num_rows} rows")

if __name__ == '__main__':
    print("Generating sample CSV files...\n")
    generate_employees_csv('employees.csv', 50)
    generate_products_csv('products.csv', 30)
    print("\nSample data generation complete!")
