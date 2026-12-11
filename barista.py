class MenuItem:
	def __init__(self, name, price):
		self.name = name
		self.price = price
class Order:
	def __init__(self,receipt):
		self.receipt = receipt
	def add_item(self,menu,item):
		menu.append(item)
	def calculate_taxes(self,menu):
		total = 0
		taxes = 0
		for each in menu:
			total += each.price
		taxes = total * 0.07
		print(f"you're paying $ {taxes} in taxes")
		return(taxes)
	def calculate_total(self,menu):
		total = 0
		taxes = self.calculate_taxes(menu)
		for each in menu:
			total += each.price
		total += taxes
		return(total)
	def print_receipt(self,menu):
		for Menu_Item in menu:
			print(f"{Menu_Item.name} {Menu_Item.price}")


def main():
   
   menu = [
       MenuItem("bagel", 3.00),
       MenuItem("burrito", 5.00),
       MenuItem("ramen", 1.50),
       MenuItem("gum", 0.50)
   ]
     
   order1 = Order([])
   order1.add_item(menu,menu[1])
   order1.add_item(menu,menu[1])
   order1.add_item(menu,menu[3])

   total = order1.calculate_total(menu)
   print("The total due is " + str(total))

   order1.print_receipt(menu)
   

if __name__ == '__main__':
    main()

