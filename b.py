def factorial(n):
    result=1
    for i in range(1,n+1):
        result=result*i
    return result

N=int(input("enter N : "))
print(factorial(N))



