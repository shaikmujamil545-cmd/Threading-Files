import threading
def c ():
    print("show_me")

t1 = threading.Thread(target= c)
t1.start()
t1.join()

