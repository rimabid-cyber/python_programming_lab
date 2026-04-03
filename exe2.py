def input_number():
    while True:
        try:
            n=int(input("n= "))
            if n >0:return n
        except:continue
def is_perfect(n):
    sum=0
    for i in range(1,n):
        if n%i ==0:
            sum +=i 
    return sum == n
def display_perfect_number(mx):
    print (f"number lower that{mx} are :"end="")
    for i in range(1,mx):
        if is_perfect(i):
            print(i,end=" ")
n=input_number()
print(is_perfect(n))
mx=input_number()
display_perfect_number(mx)
