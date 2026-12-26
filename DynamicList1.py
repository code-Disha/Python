
def main():
    Data=[]

    Size=int(input("enter number of elements : "))

    print("please enter the element :")
    
    for i in range(Size):
        No=int(input()) 
        Data.append(No)

    print("user entered data :",Data)    

if __name__=="__main__":
    main()