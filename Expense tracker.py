#Amount Extraction 
def extract_amount(message):
    amount_start = message.find("Ksh") + 3  # Find the starting index of the amount
    amount_end = message.find(" ", amount_start)  # Find the ending index of the amount
    amount = message[amount_start:amount_end]  # Extract the amount
    return float(amount.replace(",", ""))

message = "TLK4X8R2QP Confirmed. Ksh1,500.00 sent to JOHN KAMAU 0712345678 on 9/12/26 at 8:45 PM. New M-PESA balance is Ksh3,250.75. Transaction cost, Ksh22.00."
amount = extract_amount(message)
print(amount)

