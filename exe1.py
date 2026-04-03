def input_number():
    while True:
        try:
            n=int(input("n="))
            if(10<=n<=999):return n
        except:continue
    