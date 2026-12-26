import time
import os

def SumCube(no):
    sum=0
    print("PID id :",os.getpid())
    for i in range(1,no+1):
        sum=sum+(i**3)

    return sum        
   

def main():
    start_time=time.perf_counter()
    Data=[10000000,20000000,30000000,40000000]
    Result=[]

    for no in Data:
        Ret=SumCube(no)
        Result.append(Ret)

    print(Result)
    end_time=time.perf_counter() 

    print(f"time required{end_time-start_time:.4f}")   

if __name__=="__main__":
    main()    
