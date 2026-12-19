def Display(*No):
    print(No)
    print(type(No))
    print(len(No))
    

def main():
    Display(10,20.3,"Pune",True)

if __name__=="__main__":
    main()