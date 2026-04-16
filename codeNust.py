class coffee :

    #initialize cofee with name and price

    def init (self, name, price):
    
       
       self.name = name 

       self.price = price 

class order :
   
    #initialize order with empty 

    def init (self):

        self.items = []

        #add coffee to order

        def add_item (self, coffee):

            self.items.append (coffee)

            print (f"added {coffee.namee} to your order !")

        #calculate tatal price    

    def total (self):

        return sum (item.price for item in self.items)
    
    #show order summary 

    def show_order (self):

        if not self.items :

            print ("no items in order.")

            return 
        
        print ("\nyour order: ")

        for i, item in enumerate (self.items, 1):

            print (f"{i}. {item.name} - ${item.price}") 

        print (F"Total : ${self.total ()}\n")   

    #handle checkout proccess 

    def checkout (self): 

        if not self.items :

            print ("your cart is empty.")

            return 
        
        self.show_order()

        comfirm = input ("proceed to checkout ?  (yes\no): ").strip().lower() 

        if comfirm == "yes":

            print ("order comfirmed ! thank you.")

            self.items.clear()

        else:
            print ("checkout cancelled.")

#display menu and handle user input            

def main ():

    menu = [

        coffee ("black", 2.5), 
        coffee ("latte", 3.5),
        coffee ("cappucino", 3.0),
        coffee ("africano", 5.0)
      
        ]
    
    order = order ()

    #user interaction      

    while True :   

        print ("\n--- coffee menu ---") 

        for i, cofee in enumerate (menu, 1):

            print (f"{i}. {coffee.name} - ${coffee.price}")

        print ("5.view order")

        print ("6.checkout")

        print ("7. exit")

        choice = input ("chose an option: ")

        if choice == ["1", "2", "3", "4"]:

            order.add_item ("menu [int(choice)] - 1")

        elif choice == "5":

            order.show_order ()

        elif choice == "6":

            order.checkout ()

        elif choice == "7"   :

            print ("thanks for visiting, Goodbye! ") 

            break

        else:

            print ("invalid choice. Try again")

if name == "__main__":

   main()