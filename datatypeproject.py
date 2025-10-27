#Basic data types
shop = "toystore"  				#str
total = 1  					#int
price = 249.1 					#float
open = True  					#bool
offer = None  					#NoneType

#Collection data types
toys = ["car", "doll", "robot", "bike"]		#list
print("Total toys:", toys)
cost = {249.1, 150, 300, 500}  			#set
print("price set:", cost)
toys.append("truck")
toys.remove("bike")
category = ("outdoor", "indoor")   		#tuple
information = {"shop": shop, "total": total} 	#dict
type = frozenset(category)			#frozenset

#Display
toys = input("Enter toy you want:")
print("\nshop name:", shop)
print("selected toy:", toys)
print("total toys:", total)
print("toy price:", price)
print("open now:", open)
print("current offer:", offer)
print("shop information:", information["shop"])
print("categories:", category[1])
print("frozen categories:", type)

