# Piggy Bank Application

# To do : Create variables and do operations with int

# Banknotes in the piggy bank : 5 TL and 10 TL

banknote1 = 5 # TL
banknote2 = 10 # TL

banknote1Count = 14
banknote2Count = 9

fivesTotal = banknote1Count * banknote1
tensTotal = banknote2Count * banknote2
totalMoney = fivesTotal + tensTotal

print("Total of the fives:",fivesTotal,"TL")
print("Total of the tens:",tensTotal,"TL")
print("Total money in the piggy bank:",totalMoney,"TL")


# Question : Why did the money in the piggy bank come out as 160 and not 160.0 ?

# My Answer : Because there is no division operation in this application and, more importantly, all of the numbers and digits used in this application are of the int type.