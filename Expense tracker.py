#Amount Extraction 
messages = ["TLK4X8R2QP Confirmed. Ksh1,500.00 sent to JOHN KAMAU 0712345678 on 9/12/26 at 8:45 PM. New M-PESA balance is Ksh3,250.75. Transaction cost, Ksh22.00.","You have received Ksh2,500.00 from JOHN KIPTOO 07XXXXXXXX on 09/12/26 at 10:24 AM. New M-PESA balance is Ksh5,800.00.","Ksh1,200.00 sent to MARY WANJIKU 07XXXXXXXX on 09/12/26 at 11:42 AM. Transaction cost Ksh15.00. New M-PESA balance is Ksh4,585.00.","You have withdrawn Ksh3,000.00 from  AGENT 123456 – NAIROBI CBD on 09/12/26 at 02:15 PM. Transaction cost Ksh29.00. New M-PESA balance is Ksh1,556.00.","Ksh450.00 paid to QUICKMART SUPERMARKET for account 123456 on 09/12/26 at 04:30 PM. Transaction cost Ksh0.00. New M-PESA balance is Ksh1,106.00."]

#Finding the amount transacted in each message
def extract_amount(message):
    amount_start = message.find("Ksh") + 3  # Find the starting index of the amount
    amount_end = message.find(" ", amount_start)  # Find the ending index of the amount
    amount = message[amount_start:amount_end]  # Extract the amount
    return float(amount.replace(",", ""))


#Identifying the type of transaction based on the message content
def transaction_type(message):
    if "sent" in message:
        return "Sent"
    elif "received" in message:
        return "Received"
    elif "paid" in message:
        return "Paid"
    elif "withdrawn" in message:
        return "Withdraw"
    else:
        return "Other"
    
def recipient(message):
    if kind == "Sent" :
        recipient_start = message.find("to ") + 3  # Find the starting index of the recipient
        recipient_end = message.find(" on", recipient_start) or message.find(" for", recipient_start)  # Find the ending index of the recipient
        recipient = message[recipient_start:recipient_end]  # Extract the recipient
        return recipient
    
    elif kind == "Received" or kind == "Withdraw":
        recipient_start = message.find("from ") + 5  # Find the starting index of the recipient
        recipient_end = message.find(" on", recipient_start)  # Find the ending index of the recipient
        recipient = message[recipient_start:recipient_end]  # Extract the recipient
        return recipient

    elif kind == "Paid":
        recipient_start = message.find("to ") + 3  # Find the starting index of the recipient
        recipient_end = message.find(" for", recipient_start)  # Find the ending index of the recipient
        recipient = message[recipient_start:recipient_end]  # Extract the recipient
        return recipient


def date(message):
    date_start = message.find("on ") + 3  # Find the starting index of the date
    date_end = message.find(" at", date_start)  # Find the ending index of the date
    date = message[date_start:date_end]  # Extract the date
    return date

totals_out = 0
totals_in = 0
    
for message in messages:
    kind = transaction_type(message)
    amount = extract_amount(message)
    sent_amount = amount if kind == "Sent" else 0
    recieved_amount = amount if kind == "Received" else 0
    paid_amount = amount if kind == "Paid" else 0
    withdrawn_amount = amount if kind == "Withdraw" else 0
    transacted_amount = sent_amount or recieved_amount or paid_amount or withdrawn_amount

    #Money in and money out 
    if kind == "Sent" or kind == "Paid" or kind == "Withdraw":
        money_out = sent_amount + paid_amount + withdrawn_amount
        money_in = 0

    elif kind == "Received":
        money_in = recieved_amount 
        money_out = 0

    totals_out += money_out
    totals_in += money_in

    #Output
    print("Transaction Type: " + kind)
    print("Transacted Amount: " + str(transacted_amount))
    print("Recipient: " + recipient(message))
    print("Date: " + date(message))
    print("Money Out: " + str(totals_out))
    print("Money In: " + str(totals_in))
            
    
   

         









    
