#Write a program to print Fibonacci Series up to nth term, as instructed by the user. Fibonacci Series has the first two terms as 0 and 1, and the rest terms are the sum of the last two numbers. Use functions as well. Fibonacci Series looks like this - 0 1 1 2 3 5 8 13 …….

n=int(input("how many terms do you want"))
first=0
second=1
for i in range(n):
    if i==0:
        print(first)
    elif i==1:
        print(second)
    else:
        num= first+second 
        print(num)
        first=second
        second=num


    