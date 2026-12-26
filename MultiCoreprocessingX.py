import multiprocessing
import time
import os

def SumCube(no):
    sum=0
    print("PID is :",os.getpid())
    for i in range(1,no+1):
        sum=sum+(i**3)

    return sum        
   

def main():
    print("pid is main process id :",os.getpid())
    start_time=time.perf_counter()
    Data=[10000000,20000000,30000000,40000000]
    Result=[]

    pobj=multiprocessing.Pool()
    Result=pobj.map(SumCube,Data)

    pobj.close()
    pobj.join()


    
    end_time=time.perf_counter()
    print(Result) 

    print(f"time required {end_time-start_time:.4f}")   

if __name__=="__main__":
    main()    
