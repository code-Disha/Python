
def SumEven(no):
    sum=0
    for i in range(2,no,2):
        sum=sum+i

    print("sum of even :",sum)

def SumOdd(no):
    sum=0
    for i in range(1,no,2):
        sum=sum+i
    print("sum of odd :",sum)
       
        
def main():

    SumEven(90000000)
    SumOdd(90000000)


   
if __name__=="__main__":
    main()

