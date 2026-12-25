def main():
    x = int(input("Enter a Number"))
    original = x
    rev = 0

    while x > 0:
      digit = x % 10
      rev = rev * 10 + digit
      x = x //10

    if original ==rev:
        print("Palindrome")

    else:
        print("Not Palindrome")

if __name__=="__main__":
    main()