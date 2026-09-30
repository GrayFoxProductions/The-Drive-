automobileterms={
    "hp":"horse power",
    "tq":"torque",
    "rpm":"revolutions per minute",
    "4wd":"all wheel drive",
    "rwd":"rear wheel drive",
    "RS":"Renn Sport",
    "M":"Motorsport",
    "dct":"Dual Clutch Transmission",
    "amg":"Aufrecht, Melcher and Großaspach",
    }

print(automobileterms["hp"])

print(automobileterms.get("dct"))

print(automobileterms.get("4cyc", "Car term not found."))