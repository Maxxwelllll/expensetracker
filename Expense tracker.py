#Amount Extraction 
messages = ["TLK4X8R2QP Confirmed. Ksh1,500.00 sent to JOHN KAMAU 0712345678 on 9/12/26 at 8:45 PM. New M-PESA balance is Ksh3,250.75. Transaction cost, Ksh22.00.","You have received Ksh2,500.00 from JOHN KIPTOO 07XXXXXXXX on 09/12/26 at 10:24 AM. New M-PESA balance is Ksh5,800.00.","Ksh1,200.00 sent to MARY WANJIKU 07XXXXXXXX on 09/12/26 at 11:42 AM. Transaction cost Ksh15.00. New M-PESA balance is Ksh4,585.00.","You have withdrawn Ksh3,000.00 from  AGENT 123456 – NAIROBI CBD on 09/12/26 at 02:15 PM. Transaction cost Ksh29.00. New M-PESA balance is Ksh1,556.00.","Ksh450.00 paid to QUICKMART SUPERMARKET for account 123456 on 09/12/26 at 04:30 PM. Transaction cost Ksh0.00. New M-PESA balance is Ksh1,106.00."]

Transactions = {
    "Sent" : "sent",
    "Received" : "recieved",
    "Paid" : "paid",
    "Withdraw" : "withdrawn"
}




def extract_amount(message):
    amount_start = message.find("Ksh") + 3  # Find the starting index of the amount
    amount_end = message.find(" ", amount_start)  # Find the ending index of the amount
    amount = message[amount_start:amount_end]  # Extract the amount
    return float(amount.replace(",", ""))

def transaction_type(message):
    for Transactions in message:
        if Transactions in message:
            print("You: " + Transactions + "Ksh. " + str(extract_amount(message)))
        else:
            print("Unknown transaction.")
        



    
