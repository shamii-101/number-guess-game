import random
n = random.randint(1,45)
a = -1
guess =1
while( a!= n):

 a= int(input("guess a number"))
 if(a>n):
  
  print("lower nomber please")
  guess+=1 
 elif(a<n):
   print("high number please")
 guess+=1
print (F"you have guessed the number {n} correctly in {guess} attempt")  

  



  
  

  



