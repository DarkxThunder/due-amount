bill_amount = float(input("Enter the total bill amount: "))

amount_paid = float(input("Enter the amount paid by the customer: "))

due_amount = bill_amount - amount_paid

if due_amount > 0:
    print("Customer still owes:", due_amount)
elif due_amount == 0:
    print("Bill is fully paid. No due amount.")
else:
    print("Extra amount paid. Return balance:", abs(due_amount))