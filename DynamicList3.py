
def main():
    Data=[]

    Size=int(input("enter number of elements : "))

    print("please enter the element :")
    
    for i in range(Size):
        No=int(input()) 
        Data.append(No)

    Sum=0

    for x in Data:
        Sum=Sum + x
    print("summation is :",Sum)    

if __name__=="__main__":
    main()