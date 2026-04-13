import threading
def check_odd(n):
     if n % 2 != 0:
        print("odd numbers")
num = int(input("Enter a odd numbers: "))
t1 = threading.Thread(target=check_odd, args=(num, ))

t1.start()
t1.join()
