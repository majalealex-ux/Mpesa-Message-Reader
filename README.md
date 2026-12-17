# M-Pesa SMS Reader

A beginner-friendly Python project that extracts transaction details from an M-Pesa confirmation SMS, performs basic financial calculations, and generates a readable transaction summary.

## Project Overview

The M-Pesa SMS Reader is a command-line application developed using Python. It allows a user to paste an M-Pesa transaction confirmation message and automatically extracts important transaction information.

The program processes the message to identify the transaction code, amount sent, recipient, new account balance, and transaction cost. It then calculates the previous balance and transaction cost as a percentage of the amount sent.

This project demonstrates how Python can be used to transform unstructured text into structured information.

## Features

- Accepts an M-Pesa confirmation message through user input.
- Extracts the transaction code.
- Identifies the amount sent.
- Extracts and formats the recipient's name.
- Retrieves the new M-Pesa balance.
- Extracts the transaction cost.
- Calculates the previous balance.
- Calculates transaction cost as a percentage of the amount sent.
- Displays a formatted transaction summary.

## Technologies Used

- Python 3
- Visual Studio Code
- Git and GitHub

## Python Concepts Demonstrated

This project applies several fundamental Python concepts:

- Variables and data types
- User input using `input()`
- String methods such as `.find()`, `.replace()` and `.title()`
- String indexing and slicing
- Type conversion using `float()`
- Arithmetic operations
- F-strings and formatted output

## How It Works

The program follows a simple data-processing workflow:

1. **Input:** The user pastes an M-Pesa confirmation SMS.
2. **Extraction:** String methods and slicing identify the relevant transaction details.
3. **Transformation:** Extracted monetary values are converted from strings into floating-point numbers.
4. **Processing:** Python performs the financial calculations.
5. **Output:** The program displays a structured transaction summary.

## Sample Input

```text
TR8M5P2 Confirmed. Ksh2,500.00 sent to MARY WANJIKU 0723456789 on 15/12/26 at 10:30 AM. New M-PESA balance is Ksh5,200.00. Transaction cost, Ksh25.00.
```

## Sample Output

```text
M-PESA TRANSACTION SUMMARY

Transaction code: TR8M5P2
Amount sent: Ksh 2,500.00
Recipient: Mary Wanjiku
New balance: Ksh 5,200.00
Transaction cost: Ksh 25.00 (1.00%)
Previous balance: Ksh 7,725.00
```

## Project Limitations

The current implementation relies on a consistent M-Pesa SMS format. It uses specific phrases and text patterns to locate transaction details.

Messages with different structures, missing information, or unexpected formatting may produce incorrect results or errors.

The application does not currently include comprehensive input validation or exception handling.

## Learning Outcomes

Through this project, I practised using Python string operations to extract information from text, converting data into numerical values, performing calculations, and generating structured output.

It also introduced me to a practical data-processing workflow that can be extended into more advanced applications.

---

*This is an educational project developed as part of my Python learning journey. It is not an official M-Pesa product or financial application.*