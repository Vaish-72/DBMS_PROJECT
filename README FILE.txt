DBMS PROJECT – LIBRARY MANAGEMENT SYSTEM
=======================================

Submitted by: [Your Name]  
MIS Number: [Your MIS]  
Course: DBMS  
Project Type: Mini Project (Frontend + Backend + SQL)

----------------------------------------------------
1. PROJECT DESCRIPTION
----------------------------------------------------

This project is a Library Management System designed using:

- MySQL (Backend Database)
- Streamlit (Frontend Web Application)
- Python (Database connectivity + UI program)
- SQL (Table creation, insertion, queries)

The application supports:
- Viewing all library tables
- Running reports such as issued books, rental income, branch performance
- Advanced queries such as overdue books, active members, and top employees
- Real-time data display directly from MySQL

----------------------------------------------------
2. FILE STRUCTURE
----------------------------------------------------

The GitHub repository contains the following:

1. app.py  
   → Streamlit UI Application (Frontend)

2. table_creation.sql  
   → Contains all CREATE TABLE statements

3. data_insertion.sql  
   → Contains INSERT statements for database population

4. CSV Files  
   → Data used to populate tables using MySQL Workbench
      - books.csv
      - members.csv
      - branch.csv
      - employees.csv
      - issued_status.csv
      - return_status.csv

5. task_sets.sql  
   → Task-specific SQL queries (Assignment Queries / Reports)

6. Queries_solution.sql  
   → Solutions to assignment questions

7. schema_diagram.png  
   → ER Diagram / Schema diagram of the database

8. Screenshots  
   → Home page, View Tables, Reports, Advanced Queries

----------------------------------------------------
3. HOW TO RUN THE PROJECT
----------------------------------------------------

Prerequisites:
- Python 3.x
- MySQL Server + MySQL Workbench
- Streamlit
- mysql-connector-python

Install dependencies:

    pip install streamlit mysql-connector-python pandas

Run Streamlit app:

    streamlit run app.py

The web dashboard will open in your browser.

----------------------------------------------------
4. DATABASE DETAILS
----------------------------------------------------

Database Name: library_db

Tables:
- branch
- employees
- members
- books
- issued_status
- return_status

All tables must be created using table_creation.sql  
Data must be inserted using CSV import or data_insertion.sql.

----------------------------------------------------
5. GITHUB LINK
----------------------------------------------------

GitHub Repository URL: 
https://github.com/Vaish-72/DBMS_PROJECT

----------------------------------------------------
6. FEATURES IMPLEMENTED
----------------------------------------------------

✔ Full MySQL backend  
✔ Streamlit frontend  
✔ Viewing all tables dynamically  
✔ Detailed reports:
   - Books issued count
   - Rental income by category
   - Branch performance  
✔ Advanced SQL queries:
   - Overdue books
   - Active members
   - Top employees  
✔ Clean UI, wide layout, responsive tables  

----------------------------------------------------
7. CONCLUSION
----------------------------------------------------

This project demonstrates:
- SQL database design
- Data population
- Backend connectivity using Python
- Frontend application creation using Streamlit
- Execution of analytical SQL queries through UI

----------------------------------------------------
END OF FILE
----------------------------------------------------
