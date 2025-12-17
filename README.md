# Mini In-Memory SQL Query Engine

## 1. Project Overview
This project is a simple SQL query engine built using Python.  
It works on CSV files instead of a real database.

The engine loads CSV data into memory and allows users to run basic SQL queries
such as SELECT, WHERE, and COUNT using a command-line interface.

The purpose of this project is to understand how SQL queries work internally.

---

## 2. Technologies Used
- Python 3
- CSV files
- No external libraries

---

## 3. Project Folder Structure
mini_sql_engine/

├── cli.py # Runs the SQL command-line interface

├── parser.py # Parses SQL queries

├── engine.py # Executes parsed queries

├── data_loader.py # Loads CSV files into memory

├── users.csv # Sample users data (100 records)

├── orders.csv # Sample orders data (100 records)

└── README.md

---

## 4. How to Run the Project

1. Open terminal / command prompt
2. Go to the project folder:
cd mini_sql_engine
Start the SQL engine:
python cli.py

To exit the program, type:
exit

## 5. Supported SQL Syntax
General Format
SELECT columns FROM table WHERE condition;

## 6. SELECT Queries
Select all columns
SELECT * FROM users;

Select specific columns
SELECT name, age FROM users;

## 7. WHERE Clause

Only one condition is supported in WHERE.

Examples:
SELECT * FROM users WHERE age > 30;
SELECT * FROM users WHERE country = 'India';

Supported operators:

=

!=

<

=

<=

## 8. COUNT Aggregation
Count all rows
SELECT COUNT(*) FROM users;

Count non-empty values in a column
SELECT COUNT(country) FROM users WHERE country = 'India';

## 9. Example Queries
SELECT * FROM users;
SELECT name, age FROM users WHERE age > 40;
SELECT COUNT(*) FROM users;
SELECT COUNT(country) FROM users WHERE country = 'USA';
SELECT COUNT(*) FROM orders WHERE amount > 3000;

## 10. Limitations

Only one table per query

No JOIN support

Only one WHERE condition

No UPDATE, INSERT, DELETE

No ORDER BY or GROUP BY

These limitations are intentional to keep the project simple.

## 11. Error Handling

The program shows clear error messages for:

Invalid SQL syntax

Missing CSV files

Invalid column names

Unsupported SQL operations

The application does not crash on errors.

## 12. Conclusion

This project demonstrates the basic working of a SQL engine using Python.
It is useful for learning how SQL queries are parsed and executed internally.