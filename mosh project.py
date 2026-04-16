
# #requirements:

  # create a loop which will contain the following :
  # ask:roll the dice ? (y/n: )
  # if user enters y (meaning yes)
  #   generare two random numbers 
  #   print them
  # if user enters n (meaning no)
  #   print  (thank you) message 
  #   terminate 
  #  else 
  #    print invalid choice 
import random 

while True :
 choice = input ("roll the dice ? (y/n) : "). lower () 
if choice == "y": #or choice  == "Y" (this is removed because anything user types will be converted to lower case because of the: .lower() function 
   die1 = random.randint (1,6)
   die2 = random.randint (1,6)
   print (f"({die1}, {die2})")
elif choice == "n" :
    print ("thanks for playing!")
    break
else:
    print ("invalid choice!") 