
import multiprocessing
import os


def SumEven():
    print("sum even main process started with pid :",os.getpid())
    print("PID of parent of sumeven is :",os.getppid())
    

def SumOdd():
     
     print("sum odd main process started with pid :",os.getpid())
     print("PID of parent of sumodd is :",os.getppid())
   
        
def main():
    print("main process started with pid :",os.getpid())
    print("PID of paraent process of main process is :",os.getppid())
    

    t1=multiprocessing.Process(target=SumEven)#thread create
    t2=multiprocessing.Process(target=SumOdd)
    

    t1.start()#request share
    t2.start()

    t1.join()
    t2.join()

   
    print("main process terminated")
      
if __name__=="__main__":

    main()

