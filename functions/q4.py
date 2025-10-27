r=int(input("enter radius: "))
import math
def area_circum(r):
    area=math.pi*r**2
    circum=2*math.pi*r
    return area,circum

area,cir=area_circum(r)
print(area)
print(cir)