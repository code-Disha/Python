def Checkeven(no):
    return (no%2==0)

def filterX(Task,Elements):
    Result=[]

    for no in Elements:
        Ret=Task(no)

        if(Ret==True):
            Result.append(no)

    return Result

def main():
    Data=[1,2,3,4,5,6]

    print("input data :",Data)

    FData=list(filterX(Checkeven,Data))
    print("data after filter :",FData)

                                             
if __name__=="__main__":
    main()