import time
import threading
# def download():
#     print("starting download")
#     time.sleep(10)
#     print("download ended")

# def upload():
#     print("starting upload")
#     time.sleep(10)
#     print("upload ended")

# def audio_call():
#     while True:
#         print("on the call")
#         time.sleep(3)

# t1 = threading.Thread(target = download)
# t2 = threading.Thread(target = upload)
# t3 = threading.Thread(target = audio_call)
# t1.start()
# t2.start()
# t3.start()

# def kill_proccess():
#     print("cleaning and endding proccess")

# t1.join()
# t2.join()
# t3.join()
# kill_proccess()
# print("application ended")
marks = [34,75,14,94,74,47,46,35,84,86,46,85,47,85,3,75,1,59,90,99]
def find_highest_mark():
    highest_mark = marks[0]
    for mark in marks:
        if mark > highest_mark:
            highest_mark = mark
    print(highest_mark)
def find_lowest_mark():
    lowest_mark = marks[0]
    for mark in marks:
        if mark < lowest_mark:
            lowest_mark = mark
    print(lowest_mark)
def people_passed():
    people_passed = 0
    for mark in marks:
        if mark >= 50:
            people_passed += 1
    print(people_passed)
t1 = threading.Thread(target = find_highest_mark)
t2 = threading.Thread(target = find_lowest_mark)
t3 = threading.Thread(target = people_passed)
t1.start()
t2.start()
t3.start()