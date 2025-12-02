# Assignment-3-Q-1
## Video Demonstration
https://youtu.be/GAuFPNsZ2zI

## Description
This project connects a Python application to a PostgreSQL database to perform CRUD (Create, Read, Update, Delete) operations on a students table.

## Requirements
- Python 3.x
- PostgreSQL (with pgAdmin)
- psycopg2 library

## Setup
1. Open pgAdmin and execute `init_students.sql` to create and populate the database.
2. In `Question1.py`, update the connection details to match your PostgreSQL setup:
EXAMPLE SNIPPET
   ```python
   conn = psycopg2.connect(
       host="localhost",
       database="school",
       user="postgres",
       password="postgres",
       port="5432"
   )
   ```
## Installations
Install the psycopg2 library by running the following in your terminal:
    pip install psycopg2

## Execution
Run the script in the directory containing `Question1.py`:
    python Question1.py
