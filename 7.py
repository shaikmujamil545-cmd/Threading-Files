import threading
def square(n):
    for i in range(1, n+1):
        print(i * i)
#input take from choice
num = int(input("Enter a number: "))

t1 = threading.Thread(target=square)

t1.start()
t1.join()