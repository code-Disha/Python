def Checkeven(no):
    return (no%2==0)

def Increment(no):
    return no+1

def Addition(A,B):
    return A+B

def filterX(Task,Elements):
    Result=[]

    for no in Elements:
        Ret=Task(no)

        if(Ret==True):
         Result.append(no)

    return Result
        
#3,5,7,9
def mapX(Task,Elements):
    Result=[]

    for no in Elements:
        Ret=Task(no)  
        Result.append(Ret)

    return Result


def reduceX(Task,Elements):
    Ret=0
    for no in Elements:
        Ret=Task(Ret,no)

    return Ret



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