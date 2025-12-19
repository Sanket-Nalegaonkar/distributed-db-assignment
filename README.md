# Distributed Database Simulation using Python

## Overview
This project simulates a distributed system where different types of data
(Users, Products, and Orders) are stored in separate SQLite databases.
Concurrent insert operations are performed using Python threading.

## Technologies Used
- Python 3
- SQLite (sqlite3)
- threading module

## Project Structure
distributed_db_assignment/
│
├── data.py
├── db_setup.py
├── inserter.py
├── main.py
└── README.md



## How to Run the Project
1. Clone the repository
2. Navigate to the project directory
3. Run the following command:


The script will:
- Create required SQLite databases
- Perform concurrent insertions
- Print the results in the console

## Notes
- No database-level validations are used
- All validations are handled in application logic
- Output order may vary due to multithreading
