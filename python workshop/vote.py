age=int(input("enter your age"))
def vote(age):
    if(age>18):
        print("eligible for vote")
    else:
        print("not eligible for vote")
    vote(age)