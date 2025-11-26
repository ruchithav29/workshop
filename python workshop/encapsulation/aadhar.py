class Aadhar:
    def __init__(self,name,aadhar_no,dob,finger_print,retina):
        self.name=name
        self.aadhar_no=aadhar_no
        self.dob=dob
        self._finger_print=finger_print
        self.__retina=retina

    def display_userData(self):
        print(f"retina:{self.__retina},aadhar_no:{self.aadhar_no}")

    def getRetina(self):
        return self.__retina

var=Aadhar("ram","4666224432","02-11-2028","sfdfsdsdf","aaaaarrrrr")
var.display_userData()
retina_var=var.getRetina()
print(retina_var)
