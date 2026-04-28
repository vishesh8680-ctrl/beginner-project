import random
def main():
    l = int(input("Enter the Lower End of the range : "))
    u = int(input("Enter the Upper End of the range : "))
    r = random.randint(l,u)
    c = 7
    while(c != 0):
        n = int(input("Enter the Number to be guessed : "))
        if(n > r and l <= n <= u):
            print("You Guessed Greater number")
            c-=1
        elif(n < r and l <= n <= u):
            print("You Guessed Lesser Number")
            c-=1
        elif(n == r and l <= n <= u):
            print(f"Correct, The Number is : {n}")
            break
if __name__ == "__main__": # it make file both program and module
    main()