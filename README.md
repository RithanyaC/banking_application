# Bank Management System

A Python-based command-line banking application with admin and customer functionalities, persistent database storage and secure password authentication.

## Features

### Admin
- Secure admin login
- Add new customers
- View all customers
- View individual customer details

### Customer
- Secure customer login
- Check account balance
- Deposit money
- Withdraw money

### Database and Security
- Persistent storage using SQLite
- Database abstraction for easier future database migration
- Password hashing using PBKDF2-HMAC-SHA256 with random salts
- Hidden password input using getpass
- Parameterized SQL queries
- Input validation and exception handling

## Project Structure

| File | Responsibility |
|---|---|
| main.py | Application entry point |
| config.py | Application configuration |
| database.py | Database operations |
| security.py | Password hashing and verification |
| auth.py | Authentication |
| admin.py | Admin operations |
| user.py | Customer operations |
| transactions.py | Transaction logic |

## Technologies Used

- Python
- SQLite
- Git and GitHub

## How to Run

Run the following command from the project directory:

`python main.py`

The SQLite database is automatically created during the first execution. The administrator must configure a password during the initial setup.

## Version History

- **V1.0:** Basic banking application using dictionaries.
- **V1.1:** Modular architecture and separation of responsibilities.
- **V1.2:** SQLite integration, database abstraction and secure password authentication.

## Future Enhancements

- Transaction history
- Fund transfers
- Improved error handling
- Automated testing
- Web-based interface

## Note

This project is developed for learning purposes and is not intended for production banking operations.