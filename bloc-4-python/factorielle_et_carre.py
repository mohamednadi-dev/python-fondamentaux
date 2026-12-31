def factorielle(n):
    result = 1
    
    for i in range(1,n+1):
        result = result * i
    return result
print(factorielle(5))
print(factorielle(0))