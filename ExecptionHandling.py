'''
def handleDivisionException():

    try:
        a = 100/0
    except Exception as e:
        print("Please check the exception as:: ",e)
    finally:
        print("finally block")
    b = 10 / 2
    print(b)

# final, finalize and finally - difference?


handleDivisionException()
'''

# without handling exceptiuon

def handleDivisionException():
    a = 100/0
    b = 10 / 2
    print(b)


handleDivisionException()