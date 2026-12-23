score = input("Enter your score: ")
try:
    score = float(score)
except:
    score = -1  # Invalid score
    print("Invalid score provided", score)
    quit()

if score >= .9:
    print("Grade: A")
elif score >= .8:
    print("Grade: B")
elif score >= .7:
    print("Grade: C")
elif score >= .6:
    print("Grade: D")
elif score < .6:
    print("Grade: F")
else:
    print("Grade: G")
