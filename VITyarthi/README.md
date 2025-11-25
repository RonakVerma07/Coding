Bank Management System (CLI)

>Overview:-
    The Bank Management System is a Python-based console application designed to simulate the essential operations of a banking institution. It creates a hierarchical system with three distinct access levels: Administrator, Staff, and Customer (Client). The system utilizes Python's dictionary data structures for data handling and the Pandas library to render organized, readable tables for data visualization.

This is a runtime-based application. Data is stored in temporary memory (dictionaries) and will reset once the program is terminated.

>Features:-
    1. Administrator Module:-
        Secure Login: Password-protected access (Default ID: 1001, Password: pass).

        Password Recovery: Built-in "Forgot Password" functionality using DOB verification.

        Staff Management: Add new staff members with auto-generated passwords.

        Full Access: View and manage both Staff and Customer databases.

        Access Control: Grant or revoke Admin/Branch Head privileges to staff.

    2. Staff Module:-
        Customer Management: Create new customer profiles.

        Account Management: Create, Update, and Delete customer accounts.

        Search Engine: robust search functionality to find customers by Name, Gender, Address, or Marital Status.

        Reporting: View all customer records in a tabular format.

    3. Customer (Client) Module
        Self-Service Banking: Users can access their own data.

        Transactions: Deposit and Withdraw funds with real-time balance updates.

        Account Inquiry: Check current balance and account status (Active/Dormant).

        Profile Management: Update personal details.

>Technologies & Tools Used:-
    Language: Python 3.13

    Data Manipulation: Pandas (Python Data Analysis Library)

    Formatting: Tabulate (Required for Pandas Markdown output)

    Standard Libraries: random (for generating unique passwords)

>Steps to Install & Run:-
    Prerequisites:-
        Ensure you have Python installed on your machine. You can download it from python.org.

    Installation:-
        Download the code: Save the provided Python script as bank_system.py.

    Install Dependencies: Open your terminal or command prompt and install the required libraries:

    Bash

    pip install pandas tabulate
    (Note: tabulate is required for the to_markdown method used in the display function).

    Running the Project:-
        Navigate to the folder containing the file in your terminal.

Run the application:-

    Bash

    python bank_system.py
    Instructions for Testing
    Since the database is empty when the program starts, follow this specific flow to test all features:

    Step 1: Login as Admin (Bootstrap the system)
    Run the program and select Option 1 (Admin).

    Enter Admin ID: 1001

    Enter Password: pass

    Select Option 1 (Staff) -> Option 1 (Add Staff data).

    Create a Staff member. Note down the ID you assign (e.g., 201).

    The system will generate a password (e.g., John1234). Note this password.

    Step 2: Login as Staff (Populate Customers)
    Quit to the main menu.

    Select Option 2 (Staff).

    (Since your code's Staff menu doesn't require login logic in the provided snippet, it goes straight to managing customers).

    Select Option 1 (Add Customers data).

    Create a Customer (ID: 301). You will be asked to create an account type (Savings/Current) and initial balance.

    Step 3: Login as Customer (Perform Transactions)
    Quit to the main menu.

    Select Option 3 (Customer).

    Select Option 1 (Create Account) if you haven't already, or skip to operations.

    Select Option 4 (Deposit Money). Enter Account Number and Amount.

    Select Option 6 (Check Balance) to verify the transaction.