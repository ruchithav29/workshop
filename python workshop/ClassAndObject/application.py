class Application:

    def __init__(self,application_name,category,company,app_size,no_of_users,ratings):
        self.application_name=application_name
        self.category=category
        self.company=company
        self.app_size=app_size
        self.no_of_users=no_of_users
        self.ratings=ratings

    def signup(self):
        print(f"{self.application_name} signup done")

    def login(self):
        print(f"welcome to {self.application_name}")

    def logout(self):
        print(f"thank you for using {self.application_name}")

    def application_name1(self):
        print(f"app name is {self.application_name}")

    def category1(self):
        print(f"category is {self.category}")

    def company1(self):
        print(f"company is {self.company}")

    def app_size1(self):
        print(f"app size is {self.app_size}")

    def no_of_users1(self):
        print(f"no_of_users is {self.no_of_users}")

    def ratings1(self):
        print(f"ratings of this application is {self.ratings}")

app1=Application("instagram","social media","meta","55","20000","4.9")
app2=Application("facebook","social media","meta","43","3000","4.7")
app3=Application("amazon","shopping","amazon","65","4000","4.6")

app1.signup()
app1.login()
app1.logout()
app1.application_name1()
app1.category1()
app1.company1()
app1.app_size1()
app1.no_of_users1()
app1.ratings1()
