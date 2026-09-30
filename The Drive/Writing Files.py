car_models=open("carmodel.txt","a")

#Adding code on same line
car_models.write(" M3")

#Adding code on new line using \n
car_models.write("\nAudi R8")

car_models.close()

#creating a new file
transmission_list=open("transmissions.txt", "w")

transmission_list.write("Dual Clutch" "\nZF8"  )

transmission_list.close()


