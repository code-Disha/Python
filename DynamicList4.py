def Summation(Values):

    Sum=0
    
    for x in Values:
            Sum=Sum + x
    print("summation is :",Sum)    
    


def main():
    Data=[]

    Size=int(input("enter number of elements : "))

    print("please enter the element :")
    
    for i in range(Size):
        No=int(input()) 
        Data.append(No)

    Summation(Data)
   
if __name__=="__main__":
    main()