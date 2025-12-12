# # At a lemonade stand, each lemonade costs $5. Customers are standing in a queue to buy 
# from you and order one at a time (in the order specified by bills). Each customer will only
#  buy one lemonade and pay with either a $5, $10, or $20 bill. You must provide the correct change 
# to each customer so that the net transaction is that the customer pays $5.
# Note that you do not have any change in hand at first.
# Given an integer array bills where bills[i] is the bill the ith customer pays, 
# return true if you can provide every customer with the correct change, or false otherwise.

# Example 1:

# Input: bills = [5,5,5,10,20]
# Output: true
# Explanation: 
# From the first 3 customers, we collect three $5 bills in order.
# From the fourth customer, we collect a $10 bill and give back a $5.
# From the fifth customer, we give a $10 bill and a $5 bill.
# Since all customers got correct change, we output true.

# Example 2:

# Input: bills = [5,5,10,10,20]
# Output: false
# Explanation: 
# From the first two customers in order, we collect two $5 bills.
# For the next two customers in order, we collect a $10 bill and give back a $5 bill.
# For the last customer, we can not give the change of $15 back because we only have two $10 bills.
# Since not every customer received the correct change, the answer is false

# Question Explanation
# Each lemonade costs $5
# If customer pays $5-No change needs
# If customer pays $10- return $5 cahnge
# If customer pays $20-return $15 change
def lemonade_stand(bills):

    #start with no money
    five=0 
    ten=0
    for i in bills:

        # Case1: if customer pays $5, no change need. Only collect $5
        if i==5:
            five+=1

        # Case2: customer pays $10 , must give back one $5    
        elif i==10:
            if five==0: #No way to give correct change, return False 
                return False
            else:  #  five>0,give one $5 and keep $10.
                five-=1
                ten+=1

        # Case 3: customer pays $20, must give back $15, in two ways($10+$5, $5+$5+$5)      
        elif i==20: 

            # condition1: $10+$5, if there is atleast one $10 and $5 
            if ten>0 and five>0:
                ten-=1
                five=-1

            # condition2: $5+$5+$5 if there more than three $5
            elif five>=3:
                five-=3 

            # if 2 conditions are fail, return False       
            else: 
                return False
            
     # if finish all customers without failing at any point, return a True       
    return True

# Main Program

# Take input as payments as string
pay=input('Enter the customers bills: ')

#convert payment string in to list
pay_list=pay.split()

#map string list into integer list for calculation
bills=[]  
for j in pay_list:
    bills.append(int(j))

# Function call
print(lemonade_stand(bills))