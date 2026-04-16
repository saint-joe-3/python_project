#generate a random number (we don't want to add this inside a loop because we only want to generate a random number only once )

#loop

  #ask the user to enter a valid number 
  #if not a valid number 
     #print an error message 
  #if number <guess 
     #print too low
  #if number >guess 
     #print too  high 
  #else 
    #print welldone! 
import random 

number_to_guess = random.randint (1,100)

try:
  guess = int(input ("guess  the number between 1 and 100: "))
#except ValueError:
# print("guess")

if guess < number_to_guess:
 print ("Too low1")
elif guess > number_to_guess:
 print ("Too high!")
else :
 print ("congratulations! you guessed the number.")
exceptValueError:
print ("please enter a valid number")