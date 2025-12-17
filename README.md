# Mini In-Memory SQL Engine

## Overview
A simple SQL query engine built in Python that runs queries on CSV files using an in-memory data model.

## Features
- SELECT *
- SELECT column list
- WHERE clause (single condition)
- COUNT(*) and COUNT(column)
- Interactive CLI

## Supported SQL Grammar
```sql
SELECT * FROM table;
SELECT col1, col2 FROM table;
SELECT * FROM table WHERE col > value;
SELECT COUNT(*) FROM table;
SELECT COUNT(col) FROM table WHERE col = value;
