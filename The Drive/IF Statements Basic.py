is_audi=True
is_s4=False
is_2018=True

if is_audi:
    print("Your car is an Audi.")

else:
    print("Your car is not an Audi.")

if is_s4:
    print("Your model is an S4.")

if is_audi and is_s4:
    print("Good choice! Your car is an Audi S4.")

if is_s4 and is_2018:
    print("You have a 2018 S4.")

elif is_s4 and not(is_2018):
    print("You have a previous generation S4.")

if is_audi and is_s4 and is_2018:
    print("Excellent, your car is a 2018 Audi S4!")

elif not(is_audi) and not(is_s4) and is_2018:
    print("You have a 2018 but is not an Audi or an S4.")