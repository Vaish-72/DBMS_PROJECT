import streamlit as st
import pandas as pd
import mysql.connector

# ----------------- DB CONNECTION -----------------
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # Your MySQL username
        password="Vaish@2007",          # Add your MySQL password here
        database="library_db"
    )

st.set_page_config(page_title="Library Management System", layout="wide")
st.title("📚 Library Management System – SQL Project Dashboard")


# ----------------- SIDEBAR MENU -----------------
menu = [
    "🏠 Home",
    "📘 View Tables",
    "🧾 Reports",
    "🔍 Advanced Queries"
]
choice = st.sidebar.radio("Menu", menu)


# ----------------- HOME PAGE -----------------
if choice == "🏠 Home":
    st.header("Welcome to the Library Dashboard")
    st.write("""
    This dashboard displays:
    - Books  
    - Members  
    - Issued & Returned Books  
    - Revenue Reports  
    - Overdue Members  
    - Branch-wise performance  
    """)


# ----------------- VIEW TABLES PAGE -----------------
elif choice == "📘 View Tables":
    st.header("📂 Database Tables")

    conn = connect()

    tables = ["branch", "employees", "members", "books", "issued_status", "return_status"]
    selected_table = st.selectbox("Select Table", tables)

    df = pd.read_sql(f"SELECT * FROM {selected_table}", conn)
    st.dataframe(df, use_container_width=True)


# ----------------- REPORTS PAGE -----------------
elif choice == "🧾 Reports":
    st.header("📊 Reports & Summary")

    conn = connect()

    # 1. Books issued count per book
    st.subheader("1️⃣ Books Issued Count per Book")
    query1 = """
    SELECT b.book_title, COUNT(ist.issued_id) AS issued_count
    FROM books b
    LEFT JOIN issued_status ist ON ist.issued_book_isbn = b.isbn
    GROUP BY b.book_title;
    """
    st.dataframe(pd.read_sql(query1, conn))

    # 2. Total rental income by category
    st.subheader("2️⃣ Total Rental Income by Category")
    query2 = """
    SELECT 
        b.category,
        SUM(b.rental_price) AS total_income,
        COUNT(*) AS issued_count
    FROM issued_status ist
    JOIN books b ON b.isbn = ist.issued_book_isbn
    GROUP BY b.category;
    """
    st.dataframe(pd.read_sql(query2, conn))

    # 3. Branch performance
    st.subheader("3️⃣ Branch Performance Report")
    query3 = """
    SELECT 
        b.branch_id,
        COUNT(ist.issued_id) AS book_issued,
        COUNT(rs.return_id) AS returned_books
    FROM issued_status ist
    JOIN employees e ON e.emp_id = ist.issued_emp_id
    JOIN branch b ON b.branch_id = e.branch_id
    LEFT JOIN return_status rs ON rs.issued_id = ist.issued_id
    GROUP BY b.branch_id;
    """
    st.dataframe(pd.read_sql(query3, conn))


# ----------------- ADVANCED QUERIES -----------------
elif choice == "🔍 Advanced Queries":
    st.header("🔍 Advanced SQL Queries")

    conn = connect()

    # 1. Overdue books (>30 days)
    st.subheader("1️⃣ Overdue Books (> 30 Days)")
    overdue_query = """
    SELECT 
        ist.issued_member_id,
        m.member_name,
        bk.book_title,
        ist.issued_date,
        DATEDIFF(CURRENT_DATE, ist.issued_date) AS days_overdue
    FROM issued_status ist
    JOIN members m ON m.member_id = ist.issued_member_id
    JOIN books bk ON bk.isbn = ist.issued_book_isbn
    LEFT JOIN return_status rs ON rs.issued_id = ist.issued_id
    WHERE rs.return_date IS NULL 
    AND DATEDIFF(CURRENT_DATE, ist.issued_date) > 30;
    """
    st.dataframe(pd.read_sql(overdue_query, conn))

    # 2. Active members (issued in last 2 months)
    st.subheader("2️⃣ Active Members (issued book in last 2 months)")
    active_query = """
    SELECT * FROM members
    WHERE member_id IN (
        SELECT DISTINCT issued_member_id
        FROM issued_status 
        WHERE issued_date >= DATE_SUB(CURRENT_DATE, INTERVAL 2 MONTH)
    );
    """
    st.dataframe(pd.read_sql(active_query, conn))

    # 3. Top employees processing most issues
    st.subheader("3️⃣ Top Employees Processing Most Issues")
    emp_query = """
    SELECT 
        e.emp_name,
        COUNT(ist.issued_id) AS books_processed
    FROM issued_status ist
    JOIN employees e ON e.emp_id = ist.issued_emp_id
    GROUP BY e.emp_name
    ORDER BY books_processed DESC
    LIMIT 3;
    """
    st.dataframe(pd.read_sql(emp_query, conn))
