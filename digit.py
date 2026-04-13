import threading
def numbers():
    for i in range(1,6):
        print("numbers:", i)

def characters():
    for j in range("A", "B", "C", "D"):
        print("characters: ", j)
t1 = threading.Thread(target=numbers)
t2 = threading.Thread(target=characters)
t1.start()
t2.start()
t1.join()
t2.join()

