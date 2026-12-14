from collections import deque

call_queue = deque()

def addCall(customerID, callTime):
    call_queue.append((customerID, callTime))
    print("Call added:", customerID, "-", callTime, "minutes")

def answerCall():
    if call_queue:
        customerID, callTime = call_queue.popleft()
        print("Answered call:", customerID, "-", callTime, "minutes")
    else:
        print("No calls to answer!")

def viewQueue():
    if call_queue:
        print("\nCurrent Call Queue:")
        for customerID, callTime in call_queue:
            print("Customer ID:", customerID, "| Call Time:", callTime, "minutes")
    else:
        print("Call queue is empty!")

def isQueueEmpty():
    if not call_queue:
        print("Queue is empty.")
    else:
        print("Queue is not empty.")

addCall(101, 5)
addCall(102, 3)
addCall(103, 7)

viewQueue()

answerCall()

viewQueue()

isQueueEmpty()