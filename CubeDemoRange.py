def SumCube(no):
    sum=0
    for i in range(1,no+1):
        sum=sum+(i**3)

    return sum        
   

print(SumCube(5))
print(SumCube(8))