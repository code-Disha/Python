def Display(Name,Marks,Age):
    print("student name:",Name)
    print("student marks :",Marks)
    print("student age :",Age)

def main():
   Display(Age=34,Name="Rahul",Marks=78.90)
   #Display(Name="Pooja",Age=36,90.89) # not allowed for 90.89
   
if __name__=="__main__":
    main()