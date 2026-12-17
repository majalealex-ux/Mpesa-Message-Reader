#M-Pesa message reader
message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."

# Transaction code
transaction_code = message[:message.find(" ")]

# Amount sent
amount_start = message.find("Ksh") + 3
amount_end = message.find(" sent")
amount = float(message[amount_start:amount_end].replace(",", ""))

# Recipient
recipient_start = message.find("to ") + 3
recipient_end = message.find(" 07")
recipient = message[recipient_start:recipient_end].title()

# New balance
balance_start = message.find("balance is Ksh") + len("balance is Ksh")
balance_end = message.find(". Transaction cost")
balance = float(message[balance_start:balance_end].replace(",", ""))

# Transaction cost
cost_start = message.find("Transaction cost, Ksh") + len("Transaction cost, Ksh")
cost = float(message[cost_start:-1].replace(",", ""))

# Work out the transaction cost as a percentage of the amount sent, rounded to 2 decimal places.
cost_percentage = (cost/amount) * 100

# Balance before transaction
previous_balance = balance + amount + cost

# Summary
print("------------------------------")
print("M-PESA TRANSACTION SUMMARY")
print("Transaction code:", transaction_code)
print("Amount sent: Ksh", amount)
print("Recipient:", recipient)
print("New balance: Ksh", balance)
print("Transaction cost: Ksh", cost, f"({cost_percentage:.2f}%)")
print("Previous balance: Ksh", previous_balance)
print("------------------------------")

print("****************************************")
# Let the user paste any M-Pesa "sent" message with input() and run the same summary on it.
user_message = input("Paste the M-Pesa 'sent' message here: ")

# Transaction code
transaction_code = user_message[:user_message.find(" ")]

# Amount sent
amount_start = user_message.find("Ksh") + 3
amount_end = user_message.find(" sent")
amount = float(user_message[amount_start:amount_end].replace(",", ""))

# Recipient
recipient_start = user_message.find("to ") + 3
recipient_end = user_message.find(" 07")
recipient = user_message[recipient_start:recipient_end].title()

# New balance
balance_start = user_message.find("balance is Ksh") + len("balance is Ksh")
balance_end = user_message.find(". Transaction cost")
balance = float(user_message[balance_start:balance_end].replace(",", ""))

# Transaction cost
cost_start = user_message.find("Transaction cost, Ksh") + len("Transaction cost, Ksh")
cost = float(user_message[cost_start:-1].replace(",", ""))

# Work out the transaction cost as a percentage of the amount sent, rounded to 2 decimal places.
cost_percentage = (cost/amount) * 100

# Balance before transaction
previous_balance = balance + amount + cost

# Summary
print("------------------------------")
print("M-PESA TRANSACTION SUMMARY")
print("Transaction code:", transaction_code)
print("Amount sent: Ksh", amount)
print("Recipient:", recipient)
print("New balance: Ksh", balance)
print("Transaction cost: Ksh", cost, f"({cost_percentage:.2f}%)")
print("Previous balance: Ksh", previous_balance)
print("------------------------------")