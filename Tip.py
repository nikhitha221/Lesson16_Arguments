def calculatetip(bill, percentage):
    tip = bill*percentage/100
    return tip

billamount = int(input("Enter the bill: "))
tippercent = float(input("Enter the tip percentage: "))
print("The tip to be paid to the waiter is" , calculatetip(billamount, tippercent))