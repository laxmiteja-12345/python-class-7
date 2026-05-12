math=int(input("Enter maths marks: "))
sci=int(input("Enter science marks: "))
eng=int(input("Enter english marks: "))
hindi=int(input("Enter HIndi marks: "))
ict=int(input("Enter IT marks: "))
T= math+sci+eng+hindi+ict
avg = int(T/5)
validRange = range(0,101)
if avg not in validRange:
    print("Invalid Input")
elif avg in range(91,101):
    print("Grade: A1")
elif avg in range(81,91):
    print("Grade: A2")
elif avg in range(71,81):
    print("Grade: B1")
elif avg in range(61,71):
    print("Grade: B2")
else:
    print("You fail")