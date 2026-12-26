from functools import reduce

CheckEven=lambda No:(No%2==0)


Increment=lambda No: No+1

Addition=lambda A,B:A+B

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
