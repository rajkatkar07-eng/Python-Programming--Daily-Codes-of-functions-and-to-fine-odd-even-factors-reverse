def main():
    x = int(input("Enter a number:"))
    prime = True

    if x < 2:
       prime = False
    for i in range (2,x):
     if x % i ==0:
        prime = False
        break
if prime:
    print(x, "is a prime Number")
else:
     print(x, "is not Prime Number")
if __name__=="__main__":
   main()
                  
        