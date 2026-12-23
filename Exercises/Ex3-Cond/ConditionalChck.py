Hrs = input("Enter Hours:")
Rt = input("Enter Rate:")

Hrs = float(Hrs)
Rt = float(Rt)

if Hrs > 40:
    OT = Hrs - 40
    Reg = 40 * Rt
    OTPay = OT * Rt * 1.5
    # print("Overtime Pay:", OTPay)
    # print("Regular Pay:", Reg)
    # print("Total Pay:", Reg + OTPay)

    Pay = Reg + OTPay
else:
    Pay = Hrs * Rt

print("Pay:", Pay)
