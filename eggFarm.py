# Egg Farm Application

# To do : Use the // and % operations in a real problem

eggCount = 1000
eggsPerCarton = 30 # Number of eggs that fit in each carton
looseEggPrice = 5.25 # Eggs that do not fit in a carton cost 5.25 TL each
cartonPrice = 142.5 # TL | Price per carton

fullCartons = eggCount // eggsPerCarton
leftoverEggs = eggCount % eggsPerCarton
missingEggCount = (fullCartons + 1) * eggsPerCarton - eggCount
leftoverEggsTotalPrice = leftoverEggs * looseEggPrice
totalIncome = fullCartons * cartonPrice + leftoverEggsTotalPrice
print("Number of full cartons:",fullCartons)
print("Number of leftover eggs:",leftoverEggs)
print("Number of missing eggs:",missingEggCount)
print("Total income:",totalIncome,"TL")
print("--------------------------------------------")

# I am temporarily pausing work on the application here, but I will continue from where I left off.

# To do in the rest of the application:

# Check: Set the number of eggs to 500. The results should be 16, 20, 10, 2385.0 in order.

# Teacher's question: When you try it with 900 eggs, how many missing eggs do you get? Does this make sense?

eggCount2 = 500
fullCartons2 = eggCount2 // eggsPerCarton
leftoverEggs2 = eggCount2 % eggsPerCarton
missingEggCount2 = (fullCartons2 + 1) * eggsPerCarton - eggCount2
leftoverEggsTotalPrice2 = leftoverEggs2 * looseEggPrice
totalIncome2 = fullCartons2 * cartonPrice + leftoverEggsTotalPrice2
print("Number of full cartons:",fullCartons2)
print("Number of leftover eggs:",leftoverEggs2)
print("Number of missing eggs:",missingEggCount2)
print("Total income amount:",totalIncome2,"TL")
print("------------------------------------------------")

eggCount3 = 900
fullCartons3 = eggCount3 // eggsPerCarton
leftoverEggs3 = eggCount3 % eggsPerCarton
print("Number of full cartons:",fullCartons3)
print("Number of leftover eggs:",leftoverEggs3)

# My answer to the teacher's question : Number of leftover eggs = 0