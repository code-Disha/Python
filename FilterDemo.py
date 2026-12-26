def CheckEven(No):
    return(No%2==0)



def main():
    Data=[1,2,3,4,5,6]

    print("input data : ",Data)

    FData=list(filter(CheckEven,Data))
    print("data after filter :",FData)

if __name__=="__main__":
    main()    
