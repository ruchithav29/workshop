class Mobile:
    def __init__(self):
        pass

    def calling(self):
        print("Invoking calling function")

    def sms(self):
        print("Invoking sms function")

    def games(self):
        print("Invoking games")

class Samsung(Mobile):
    def cam(self):
        print("Invoking camera method")

    def video(self):
        print("Invoking video method")

    def music(self):
        print("Invoking music method")

samsung=Samsung()
samsung.music()
samsung.sms()
mobile=Mobile()
mobile.games()



