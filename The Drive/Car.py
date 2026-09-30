class Car:
    def __init__(self,brand,model,division,cartype,zerotosixty):
        self.brand=brand
        self.model=model
        self.division=division
        self.cartype=cartype
        self.zerotosixty=zerotosixty

    def is_supercar(self):
        if self.zerotosixty <=3.9:
            return True

        else:
            return False



