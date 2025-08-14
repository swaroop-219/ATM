from datetime import datetime
balance=10000
pin=1234
transactions=[]
while True:
    print("welcome to ATM")
    print("insert the card here")

    inserted=int(input('1-Yes,0-No:'))

    if inserted ==1:
        user_pin=int(input(" enter the 4 digit pin "))
        if user_pin==pin:
            print('''
                available language :
                1. English
                2. Hindi
                ''')
            language=int(input("select above any language "))
            
            print('''
                1. Deposit
                2. withdrawal
                3.Balance Check
                4.PIN change
                ''')
            option=int(input("select any one of the options above "))
            if(option==1):
                amount=int(input("feed the cash: "))
                if amount % 100==0:
                    print("cash has been accepted")
                    balance+=amount
                    transactions.append(amount)
                else:
                    print("invalid cash: feed only multiple of 100")
                    
            elif(option==2):
                amount=int(input("enter the amt : "))
                if amount<balance and amount%100 == 0:
                    print("collect the cash")
                    balance-=amount
                    transactions.append(-amount)
                else:
                    print("insufficient balance")
                    
            elif(option==3):
                datetime= datetime.now()
                print(datetime)
                date = datetime.strftime("%d/%m/%Y")
                time = datetime.strftime("%I:%M:%S%p")
            
                print(f'''
                     Canara ATM
                     Date: {date}        Time: {time}
                     Available Balance: {balance} 
                      ''')
                for transaction in transactions:
                    print("Transaction Amount:", transaction)
                print("balance:", balance)
                    
            elif(option==4):
                old_pin=int(input("enter old pin"))
                if old_pin==pin:
                    new_pin=int(input("enter new pin"))
                    pin=new_pin
                else:
                    print("INVALID PIN")
            
            else:
                print("invalid")