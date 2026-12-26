import time
import multiprocessing


def SumEven(no):

    sum=0
    print("sum even started",sum)
    for i in range(2,no,2):
        sum=sum+i

    print("sum of even :",sum)

def SumOdd(no):
    sum=0
    print("sum odd started",sum)
    for i in range(1,no,2):
        sum=sum+i

    print("sum of odd :",sum)
       
        
        
def main():
    print("main thread started")
    start_time=time.perf_counter()

    t1=multiprocessing.Process(target=SumEven, args=(90000,))#thread create
    t2=multiprocessing.Process(target=SumOdd, args=(90000,))
    

    t1.start()#request share
    t2.start()

    t1.join()
    t2.join()

    end_time=time.perf_counter()

    print(f"Time required : {end_time-start_time :.4f}")

    print("main thread terminated")
    


   
if __name__=="__main__":
     main()
         
        
         
          

