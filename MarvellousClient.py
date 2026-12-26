from MarvellousTools import *

Checkeven=lambda no:(no%2==0)

Increment =lambda no: no+1

Addition=lambda A,B: A+B

def main():
    Data=[1,2,3,4,5,6,7,8,9]

    print("input data :",Data)

    FData=list(filterX(Checkeven,Data))
    print("data after filter :",FData)#2,4,6,8

    MData=list(mapX(Increment,FData))
    print("data after map",MData)#3,5,7,9

    RData=reduceX(Addition,MData)
    print("data after reduce",RData)

                                             
if __name__=="__main__":
    main()
                
