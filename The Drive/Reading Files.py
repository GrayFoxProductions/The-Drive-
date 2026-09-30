car_model= open("carmodel.txt" , "r")

#tests to see file is readable
print(car_model.readable())

#reads entire file
print(car_model.read())

car_model.close()



