import sqlite3
import csv
import os

# Connect to the database
conn = sqlite3.connect('chroma.sqlite3')
cursor = conn.cursor()

# Get all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print(f"Found {len(tables)} tables to export")

# Create a directory for CSV files
csv_dir = "csv_exports"
if not os.path.exists(csv_dir):
    os.makedirs(csv_dir)

# Export each table to CSV
for table in tables:
    table_name = table[0]
    print(f"\nExporting table: {table_name}")
    
    # Get column names
    cursor.execute(f"PRAGMA table_info({table_name});")
    columns = cursor.fetchall()
    column_names = [col[1] for col in columns]
    
    # Get all data
    try:
        cursor.execute(f"SELECT * FROM {table_name};")
        rows = cursor.fetchall()
        
        # Write to CSV
        csv_file = os.path.join(csv_dir, f"{table_name}.csv")
        with open(csv_file, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(column_names)  # Write header
            writer.writerows(rows)         # Write data
        
        print(f"  - Exported {len(rows)} rows to {csv_file}")
        
    except Exception as e:
        print(f"  - Error exporting {table_name}: {e}")

# Also create a summary file
summary_file = os.path.join(csv_dir, "database_summary.csv")
with open(summary_file, 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Table Name', 'Row Count', 'Column Count'])
    
    for table in tables:
        table_name = table[0]
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {table_name};")
            row_count = cursor.fetchone()[0]
            
            cursor.execute(f"PRAGMA table_info({table_name});")
            col_count = len(cursor.fetchall())
            
            writer.writerow([table_name, row_count, col_count])
        except Exception as e:
            writer.writerow([table_name, f"Error: {e}", "N/A"])

print(f"\nExport complete! CSV files saved to '{csv_dir}' directory.")
print(f"Summary saved to: {summary_file}")

conn.close()
