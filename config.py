from flask import Flask
from pymongo import MongoClient

class Db:
    
    @staticmethod
    def db_con(table):
        try:
            connection = MongoClient('mongodb://127.0.0.1:27017')
            data_base = connection['bank']
            table = data_base[table]
            return table
        except:
            print('Connection failed')
            return []

class Bank: #class bank 
    
    def login(self):  #login function
        try:
            email = input('\nEnter your email : ')
            if not '@gmail.com' in email:  raise ValueError('Invalid email')
            password = input('Enter password : ')
            if len(password) < 5 : raise ValueError('Password must greaterthan 5 characters')
            user = self.users.find_one({'email':email,'password': password})

            if user:
                return Account(user).menue()
            else:
                print('User not found or Invalid credentials')
            
        except ValueError as e:
            print(f'error : {e}')
        
    def signUp(self,**data): #signup function
        try:
           check_email = self.users.find_one({'email':data['email']})
           if not check_email :
                self.users.insert_one({'name':data['name'],'email':data['email'],'password':data['password'],'balance' : 0, 'transaction':[]})
                print('User rejistered successesfully')
                self.login()
           else:
               print('error : Email already exists')    
        except:
            print('error : Somthing went wrong rejistering user')         
    
    @property
    def users(self):  ##user collection from database - property
        
        return Db.db_con('users') 
    
class Account(Bank):  #class account to inside the app
    
    def __init__(self,user):
        self.id = user['_id']
        self.name = user['name']
        self.email = user['email'] 
        self.__password = user['password']
        self.__balance = user['balance']
        self.transaction = user['transaction']
        
    def show_balance(self): ##view balance function
        
            print(f'\nHi {self.name} your bank balance is : {self.__balance}')
    
    def deposite(self,amount):  #deposite function
        
        if amount <= 0 :
            print('error : Deposite amount must greater than 0')
        else:
            self.__balance+=amount
            self.transaction.append(f'Rs : {amount} deposited to your Account, balance is : {self.__balance}')
            self.users.update_one({'_id':self.id},{'$set':{'balance':self.__balance,'transaction':self.transaction}})
            print(f'Rs : {amount} deposited to your account Successfully, balance is : {self.__balance}') 
    
    def withdraw(self,amount): #withdraw function
        if amount <= 0 :
            print('error : Withdraw amount must greaterthan 0')
        elif amount > self.__balance :
            print('error : Insuficient Fund')
        else:
            self.__balance -= amount
            self.transaction.append(f'Rs : {amount} withdrawal successfull in you Account, balance is : {self.__balance}') 
            self.users.update_one({'_id':self.id},{'$set':{'balance':self.__balance,'transaction':self.transaction}}) 
            print(f'Rs : {amount} withdrawall successfull in your bank account, balance is : {self.__balance}') 
    
    def transfer_money(self,receiver,amount): #amount transfer function
        if amount <=0 :
            print('error : Transfer amount must greaterthan 0')
        elif amount > self.__balance :
            print('error : Insufficient Fund')
               
        else :
            self.__balance -= amount
            self.transaction.append(f"Rs : {amount} transferd to {receiver['name']} in your account, balance is : {self.__balance}")
            self.users.update_one({'_id':self.id},{'$set':{'balance':self.__balance,'transaction':self.transaction}})
            self.users.update_one({'_id':receiver['_id']},{'$set':{'balance':receiver['balance']+amount,'transaction':receiver['transaction']+[f'Rs : {amount} received from {self.name}']}})
            print(f"Rs : {amount} transfer successfull to {receiver['name']}")
                               
                
            
    def menue(self): ## this one is submenu
        
        print(f'\nLogin success Welcome {self.name}')
        while True:
            
            try:
                inp = int(input('\nChoose an option\n1.View balance\n2.Deposite\n3.Withdraw\n4.Transfer Money\n5.View transaction\n6.Logout\nEnter here : '))
                
                if inp == 1 :
                    
                    self.show_balance() 
                
                elif inp == 2 :
                    
                    deposite_amount = int(input('\nEnter deposite amount : '))
                    self.deposite(deposite_amount)
                        
                elif inp == 3 :
                    
                      withdraw_amount = int(input('\nEnter withdraw amount : '))
                      self.withdraw(withdraw_amount) 
                      
                elif inp == 4 :
                    
                      email = input('\nEnter email to transfer money : ')
                      if email[0].isdigit() : raise ValueError('Reciever email cannot start with number')
                      if email == self.email : raise ValueError('Self transfer cannot to same account')
                      reciever = self.users.find_one({'email':email})
                      
                      if reciever :
                        transfer_amount = int(input('Enter transfer amount : ')) 
                        self.transfer_money(reciever,transfer_amount)
                      else:
                          print('error : User not found')   
                
                elif inp == 5 :   #view all transactions
                    print('')
                    for val in self.transaction :
                        print(val)    
                
                elif inp == 6 : #logout
                    print('\nLogout successfull')
                    break                  
                           
            except ValueError as e:
                print(f'error : {e}') 
                break                  


def start():  ##this one is main menu
    while True:
        try:
            inp = int(input('\nChoose an option : \n1.Login\n2.SignUp\n3.Exit\nEnter here : '))
            
            if inp == 1 : ## login process calling
                Bank().login()
                
            elif inp == 2 : ## Sign up process calling
                
                name = input('\nEnter your name : ')
                if name[0].isdigit() : raise ValueError('Your name can not start with number')
                email = input('Enter your email : ')
                if not '@gmail.com' in email : raise ValueError('Invalid email')
                if email[0].isdigit() : raise ValueError('Your email cannot start with number')
                pas = input('Enter your password : ')
                if len(pas) < 5 : raise ValueError('Password must greaterthan 5 character')
                
                Bank().signUp(name = name,email=email,password = pas)
            
            elif inp == 3 :   #Exit
                
                print('\nExit clicked')
                break    
                    
        except ValueError as e :
            print(f'error : {e}')         
              
start()       #starting function       