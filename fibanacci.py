n=10
fib=[0,1]
for i in range(10):
    m=fib[i-1]+ fib[i-2]
    fib.append(m)
print(fib)
