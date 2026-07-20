try:
    n=[2,4,6,8]
    print(n[2]/0)
except zerodivisionError:
    print("demominator cannot be  0")
except indexError:
    print("indexoutofbound")
finally:
    print("this is finally block")
        
