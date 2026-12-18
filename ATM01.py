#ATM 01 testing 

#storage system

dital = []

user ={
    "name":"uchiha",
    "pin":2107,
    "amount":20000
}

name_01 = user.get("name")
pin_01=user.get("pin")
amount_01=user.get("amount")

#asking system

while True:
    print("1.Existing Account:")
    print("2.New Account:")

    user_02 = int(input("Enter Number beteen 1 & 2 : "))

#candition 1 checking allready having account 

    def candition_01(user_02):
        while True:  
            if user_02==1:
                name=input("Enter your name: ")
                pin=int(input("Enter your PIN: "))
                print("don't shere you PIN!")
                if name==name_01:
                    if pin==pin_01:
                        print("Welcome!")
                        break
                    else:
                        print("Woring PIN!")
                else:
                    print("Woring Name!")
        
        while True:
            if name==name_01 and pin==pin_01:
                print("1 Check the blance:")
                print("2 withdraw money:")

                candition_011=int(input("Enter 1 & 2 number between as: "))

                if candition_011==1:
                    print("<===============(Total amount)===============>")
                    print("Account Name:\t",name_01)
                    print("Total Blance$:",amount_01)
                    print("<===============(Thank's)===============>")
                    num_01=input("Enter Yess & noo To withdaw: ")
                    

#After candition 1 ask for witdrow system

                    if num_01=="yes":
                        withdraw_amount02=int(input("Enter the Amount:"))
                        withraw_num01=withraw(withdraw_amount02)
                    elif num_01=="No":
                        print("Thank you for vesitng")
                        break    #break the candition 

                    else:
                        print("Worang input chose yes or no:")
                
            elif candition_011==2:
                withdraw_amount = int(input("Enter withdraw amount: "))
                withraw_num=withraw(withdraw_amount)

            else:
                print("Worng input Enter the number between 1 and 2")

#witdraw amount system 

    def withraw(withdraw_amount):
        
        if withdraw_amount<=amount_01:
            total=amount_01-withdraw_amount

            print("<===============ATM===============>")

            print("Account Name:\t",name_01)
            print("Total Amount:\t",total)
            print("collect your amount!")

            print("<===============ATM===============>")

#candition 2 cheak new account adding

    def candition_02(user_02):
        if user_02==2:
            print("==============fill the dital===============")

            name =input("Enter your name: ")
            pin = int(input("Enter 4 digits number: "))
            print("Don't share your PIN anyone!")
            amount = float(input("Enter the Amount: "))

            user ={
                "name":name,
                "pin":pin,
                "amount":amount
            }

            dital.append(user)

            print("====================Welcome===============")
            print("***********welcome to our Bank************")
            print("====================Welcome===============")

#calling the fanction        

    check_candition_01=candition_01(user_02)
    check_candition_02=candition_02(user_02)
