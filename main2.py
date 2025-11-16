bp=int(input("enter the buying price:"))

sp=int(input("Enter the selling price:"))

if sp>bp:
 
  profit=sp-bp
  print("You made a profit of:",profit)

elif bp>sp:
  
  loss=bp-sp

  print("You made a loss of:",loss)

else:
  
  print("else if profit or loss not made")
  
