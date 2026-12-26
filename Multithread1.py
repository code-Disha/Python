#serial process
def Add(A,B):
   
    Ans=A+B
    print("Addition is  :",Ans)

def Sub(A,B):
     
     Ans=A-B
     print("subtraction is",Ans)
def main():
   print("mainthread started")

   Add(11,10)
   Sub(11,10)

print("mainthread terminated")
   
if __name__=="__main__":
   main()     