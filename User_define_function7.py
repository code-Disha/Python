def Addition(No1,No2):
    Result=0
    Result=No1+No2
    return Result

def Subtraction(No1,No2):
    Result=0
    Result=No1-No2
    return Result

def main():

    Value1=int(input("enter first number "))
    Value2=int(input("enter second number "))

    Ans=Addition(Value1,Value2)
    print("addition is: ",Ans)

    Ans=Subtraction(Value1,Value2)
    print("subtraction is: ",Ans)
    
if __name__ == "__main__":
    main()
