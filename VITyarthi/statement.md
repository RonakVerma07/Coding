>Problem Statement:-
    In traditional or manual banking systems, record-keeping is often done using physical ledgers or disjointed spreadsheets. This leads to several critical issues:-

        Data Redundancy & Inconsistency: The same customer data might be stored differently in various files, leading to errors.

        Slow Transaction Processing: Manual calculation of deposits and withdrawals is time-consuming and prone to human arithmetic errors.

        Lack of Data Security: Physical records are difficult to secure, and unauthorized personnel can easily access sensitive customer information.

        Reporting Difficulty: Generating a clear list of all active staff or customers requires manually compiling data, which is inefficient.

    This project aims to solve these problems by automating the banking process through a centralized Console-based application that ensures data integrity, fast calculation, and role-based access control.

>Scope of the Project:-
    The scope of this Bank Management System is defined by the following boundaries:-

        In-Scope (What the system does):-

            CRUD Operations: The system handles Creation, Reading, Updating, and Deletion of records for both Staff and Customers.

            Transaction Processing: It performs real-time arithmetic operations for deposits and withdrawals, updating account balances instantly.

            Role-Based Access: It distinguishes between three specific user roles (Admin, Staff, Client) and restricts features based on the active user.

            Data Visualization: It utilizes the Pandas library to present complex dictionary data in clean, readable table formats.

        Out-of-Scope (Limitations):-

             Persistent Storage: The current version uses volatile memory (dictionaries); data is lost when the program terminates (no SQL/File handling integration).

            GUI: The interface is strictly Command Line (CLI), not a graphical window.

            Inter-bank Transfers: The system supports internal transactions (Deposit/Withdraw) but not transfers between different customers.

>Target Users:-
    The application is designed for three distinct user groups, each with specific privileges:-

    Bank Administrator (Super User):-

        Has the highest level of authority.

        Responsible for managing the workforce (adding/removing staff).

        Can view all confidential data across the bank.

    Bank Staff (Tellers/Branch Managers):-

        Operational users who deal directly with customers.

        Responsible for onboarding new clients and managing account details.

        Can update customer profiles (address, contact info).

    Customers (End Users):-

        Individuals who hold accounts with the bank.

        Use the system for self-service tasks like checking balances, depositing cash, or withdrawing funds.

>High-Level Features:-
    1. Secure Authentication System:-

        Admin Login: Secured via hardcoded credentials with a password recovery mechanism based on Date of Birth verification.

        Auto-Generated Credentials: When new staff members are added, the system automatically generates a unique, secure password using the random module.

    2. Account Management Engine:-

        Dynamic Account Creation: Supports multiple account types (Savings and Current).

        Status Tracking: Accounts can be flagged as 'Active' or 'Dormant', affecting their usability.

        Data Validation: The system checks for duplicate IDs before creating new records to prevent data corruption.

    3. Transaction Processing System:-

        Real-time Updates: Deposits and withdrawals update the Accounts dictionary immediately.

        Balance Safety: (Implied feature for future dev) logic to prevent withdrawing more than the available balance.

    4. Advanced Reporting & Search:-

        Tabular Display: Integrates pandas and tabulate to render raw data into professional, grid-formatted reports.

        Multi-Attribute Search: Users can search the database not just by ID, but by Name, Gender, Address, or Marital Status.

    5. Data Maintenance:-

        Modification Suite: Allows specific fields (Name, Age, Address, etc.) to be updated individually without rewriting the whole record.

        Cascading Deletion: When a customer is deleted, their associated bank account details are also removed to maintain database hygiene.