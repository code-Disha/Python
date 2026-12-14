import Arithmatic as AR

def main():

    Value1=int(input("enter first number "))
    Value2=int(input("enter second number "))

    Ans=AR.Addition(Value1,Value2)
    print("addition is: ",Ans)

    Ans=AR.Subtraction(Value1,Value2)
    print("subtraction is: ",Ans)
    
if __name__ == "__main__":
    main()
