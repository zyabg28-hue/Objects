class Car:
	def __init__(self, make, model, mpg):
		self.make = make
		self.model = model
		self.mpg = mpg

def main():
	car1 = Car("Toyota", "Prius", 35)
	car2 = Car("Subaru","Outback", 32)
	car3 = Car("Ford", "F150", 25)

	parking_lot = [car1, car2, car3]

    ## Write a program to sum the mpg of each car.

	total_mpg = 0
	for car in parking_lot:
		total_mpg += car.mpg

	average_mpg = total_mpg / len(parking_lot)
	print(average_mpg)

main()
