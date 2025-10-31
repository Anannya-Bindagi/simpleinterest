
import sys
def calculate_simple_interest(principal, rate, time):
    """calculate simple interest given principal, rate, time."""
    return (principal * rate * time)/100

if __name__== "__main__":
    print("===simple Interest calculator===")
    try:
        if len(sys.argv) == 4:
            #case 1: arguments passed(for jenkis or CLI)
            p = float(sys.argv[1])
            r = float(sys.argv[2])
            t = float(sys.argv[3])
        else:
            #case 2: no arguments passed (for console use)
            p = float(input("Enter the principle amount: "))
            r = float(input("Enter the rate of interest(%): "))
            t = float(input("Enter the time in years: "))
            
        print("\n===progrm parameters===")
        print("principal amount: ", p)  
        print("rate of interest: ", r)
        print("time in years: ", t)  
        interest = calculate_simple_interest(p, r, t)
        print(f"\n simple interest = {interest:.2f}")
    except ValueError:
           print("invalid input! please enter numeric values.")    
                