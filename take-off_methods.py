v = 500

class class_Planet_Earth:
    Mass1 = (5.9722*10**24)
    Radius_astronomical_object = 6371000 #in meters, right now I'm using the average, but later on we could also code the oblate spheroid

planet_earth = class_Planet_Earth

def exit_velocity_calc(Grav_Const): #at the moment this if only for Earth
    import math
    Mass1 = planet_earth.Mass1
    Radius_astronomical_object = planet_earth.Radius_astronomical_object
    exit_velocity = math.sqrt((2*Grav_Const*Mass1)/Radius_astronomical_object)
    return exit_velocity
exit_velocity = exit_velocity_calc(Grav_Const)


def acceleration_Cent_launcher(a):
    radius = int(input("input radius of centrifugal launcher:"))
    alpha = a/radius
    return alpha


if v >= exit_velocity:
    print("launch sucessful")
else:
    print("You launched our astronauts to an early grave!")

