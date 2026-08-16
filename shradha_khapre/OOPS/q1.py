class ban:
    def __init__(self, balance, acc):
          self.bal= balance
          self.acc_no= acc
          
    def credit(self, amount):
        self.bal += amount
        print(amount, "is credited")
        print("avl_balance = ", self.avl_bal())      
          
    def debit(self, amount):
        self.bal -= amount
        print(amount, "is debited")
        print("avl_balance = ", self.avl_bal())     
          
    def avl_bal(self):
        return self.bal    
          
s1 = ban(10000, 1234)
print("balance-",s1.bal, "account no -",s1.acc_no)
s1.credit(1000) 
s1.debit(2000) 

       