def Addition(No1,No2):
    Result=0
    Result=No1+No2
    return Result

def main():

    Value1=int(input("enter first number "))
    Value2=int(input("enter second number "))

    Sum=Addition(Value1,Value2)

    print("addition is: ",Sum)

if __name__ == "__main__":
    main()
