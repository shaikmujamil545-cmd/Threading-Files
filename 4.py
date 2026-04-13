import threading

def characters():
    print("Hello", "Mujamil")

t1 = threading.Thread(target=characters)
t1.start()
t1.join()