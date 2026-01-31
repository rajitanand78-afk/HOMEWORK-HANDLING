a=float(input("ENTER YOUR AGE: "))

try:
    if a<18:
        raise ValueError
        print("YOU ARE NOT ELIGIBLE TO VOTE")
    else:
        print("BJP OR CONGRESS") 
except ValueError as e:
    print(e)           