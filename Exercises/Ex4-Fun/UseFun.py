def computepay(Hr, Rt):
    Hr = float(Hr)
    Rt = float(Rt)
    if Hr <= 40:
        pay = Hr * Rt
    else:
        pay = (40 * Rt) + ((Hr - 40) * (Rt * 1.5))
    return pay


hours = input("Enter Hours: ")
rate = input("Enter Rate: ")
pay = computepay(hours, rate)
print("Pay", pay)
