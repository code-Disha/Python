from functools import reduce

def CheckEven(No):
    return(No%2==0)


def Increment(No):
    return No+1

def Addition(A,B):
    return A+B

def main():
    Data=[1,2,3,4,5,6]

    print("input data : ",Data)

    FData=list(filter(CheckEven,Data))
    print("data after filter :",FData)

    MData=list(map(Increment,FData))
    print("data after map",MData)

    RData=reduce(Addition,MData)
    print("data after reduce",RData)

if __name__=="__main__":
    main()    
