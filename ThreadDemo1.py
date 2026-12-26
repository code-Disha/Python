import threading 

def main():
    print("inside main :",threading.get_ident())

if __name__=="__main__":
    main()

