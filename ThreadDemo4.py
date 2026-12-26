import threading 

def Demo():
    print("inside Demo :",threading.get_ident())

def Hello():
    print("inside Hello :",threading.get_ident())
    
def main():
    print("inside main :",threading.get_ident())

    t1=threading.Thread(target=Demo)
    t2=threading.Thread(target=Hello)
    
    t1.start()
    t2.start()

if __name__=="__main__":
    main()

