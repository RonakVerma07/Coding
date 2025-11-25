print("",'='*100,'\n','\t\t\tWELCOME TO BANK MANAGEMENT SYSTEM\t\t\t','\n','\r','='*100)

import pandas as pd
import random

Administrator={1001:'pass'}
Staff={'Staff ID':['Name','Age','Gender','DOB','Contact','Address','Designation','Branch','Access']}
Customers={'Customer ID':['Name','Age','Gender','DOB','Contact','Address','Marital Status']}
Accounts={'Customer ID':[['Account Number','Account Type','Balance','Branch','DOO',"Account Status\n'A' for active\n'D' for dormant"]]}

def Create(CustID):
    while True:
        try:
            acctype=int(input("Account type:-\n1)Savings\n2)Current\n"))
            if acctype==1:
                typ='S'
                break
            elif acctype==2:
                typ='C'
                break
            else:
                print("Invalid Choice\n")
        except ValueError:
            print("Invalid input\n")
    try:
        cacc=int(input("Account Number:-"))
        bal=float(input("Balance:-"))
        bran=input("Branch:-")
        doo=input("Date Of Opening (DD/MM/YYYY):-")
    except ValueError:
        print("Invalid input\n")
    while True:
        try:
            sta=int(input("Account Status:-\n1)Active\n2)Dormant\n"))
            if sta==1:
                ta='A'
                break
            elif sta==2:
                ta='D'
                break
            else:
                print("Invalid Choice\n")
        except ValueError:
            print("Invalid input\n")
    details=[cacc,typ,bal,bran,doo,ta]
    if CustID not in Accounts:
        Accounts[CustID]=[details]
    else:
        Accounts[CustID].append(details)
         
def Add(field):
    if field=='Staff':
        no=int(input("How many staff's do you want to add:-"))
        while no>0:
            try:
                ID=int(input("Enter Staff ID:-"))
                if ID not in Staff:
                    sname=input("Name:-")
                    sage=int(input("Age:-"))
                    sgen=input("Gender:-")
                    sdob=input("Date Of Birth (DD/MM/YYYY):-")
                    scon=int(input("Contact:-"))
                    sadd=input("Address:-")
                    sdes=input("Designation:-")
                    sbra=input("Branch:-")
                    sacc=int(input("Access given\n1)Admin\n2)Branch Head\n3)Staff\n"))
                    if sacc==1:
                        acc='A'
                    elif sacc==2:
                        acc='H'
                    elif sacc==3:
                        acc='S'
                    else:
                        print("Invalid Choice\n")
                    details=[sname,sage,sgen,sdob,scon,sadd,sdes,sbra,acc]
                    Staff.setdefault(ID,details)
                    if acc.lower() in 'ah':
                        number=random.randint(1000,1000000)
                        password=sname+str(number)
                        Administrator.setdefault(ID,password)
                        print("System generated password:-\n",password)
                else:
                    print("Staff ID already exist\n")
            except ValueError:
                print("Invalid input\n")
            no-=1
        print("Staffs added sucessfully\n")
    elif field=='Client':
        try:
            ID=int(input("Enter Customer ID:-"))
            if ID not in Customers:
                cname=input("Name:-")
                cage=int(input("Age:-"))
                cgen=input("Gender:-")
                cdob=input("Date Of Birth (DD/MM/YYYY):-")
                ccon=int(input("Contact:-"))
                cadd=input("Address:-")
                cdes=input("Marital Status:-")
                details=[cname,cage,cgen,cdob,ccon,cadd,cdes]
                Customers.setdefault(ID,details)
                Create(ID)
            else:
                print("Customer ID already exist\n")
        except ValueError:
            print("Invalid input\n")
        print("Customer details added sucessfully\n")
    else:
        no=int(input("How many customer's do you want to add:-"))
        while no>0:
            try:
                ID=int(input("Enter Customer ID:-"))
                if ID not in Customers:
                    cname=input("Name:-")
                    cage=int(input("Age:-"))
                    cgen=input("Gender:-")
                    cdob=input("Date Of Birth (DD/MM/YYYY):-")
                    ccon=int(input("Contact:-"))
                    cadd=input("Address:-")
                    cdes=input("Marital Status:-")
                    details=[cname,cage,cgen,cdob,ccon,cadd,cdes]
                    Customers.setdefault(ID,details)
                    Create(ID)
                else:
                    print("Customer ID already exist\n")
            except ValueError:
                print("Invalid input\n")
            print("Customer details added sucessfully\n")
            no-=1
        
            
def Displayall(field):
    df_vertical=pd.DataFrame(field)
    df_horizontal=df_vertical.T
    df_horizontal.columns=df_horizontal.iloc[0]
    df_final=df_horizontal[1:]
    print(df_final.to_markdown(tablefmt="grid",stralign="center"))

def Search(tempfield,field,index=None,search=None):
    found=False
    if search==None:
        for i in field:
            if i==index:
                tempfield.setdefault(i,field[i])
                found=True
    else:
        for i in field:
            if str(field[i][index]).lower()==search.lower():
                tempfield.setdefault(i,field[i])
                found=True
    if found:
        Displayall(tempfield)
    else:
        print("No records found\n")

def selectstaff():
    try:
        while True:
            tempfield={'Staff ID':['Name','Age','Gender','DOB','Contact','Address','Designation','Branch','Access']}
            ch0=int(input("What do you want:-\n1)Search staffs by a category\n2)Search a staff by ID\n3)Exit\n..."))
            if ch0==1:
                ch1=int(input("Enter your choice:-\n1)Search by name\n2)Search by age\n3)Search by gender\n4)Search by address\n5)Search by designation\n6)Search by branch\n..."))
                if ch1==1:
                    name=input("Name:-")
                    Search(tempfield,Staff,0,name)
                elif ch1==2:
                    age=input("Age:-")
                    Search(tempfield,Staff,1,age)
                elif ch1==3:
                    gen=input("Gender:-")
                    Search(tempfield,Staff,2,gen)
                elif ch1==4:
                    add=input("Address:-")
                    Search(tempfield,Staff,5,add)
                elif ch1==5:
                    des=input("Designation:-")
                    Search(tempfield,Staff,6,des)
                elif ch1==6:
                    bran=input("Branch:-")
                    Search(tempfield,Staff,7,bran)
                else:
                    print("Invalid Choice\n")
            elif ch0==2:
                tempid=int(input("Enter Staff ID:-"))
                Search(tempfield,Staff,tempid)
            elif ch0==3:
                print("Exiting...\n",'-'*100)
                break
            else:
                print("Invalid Choice\nTry again...\n")
    except ValueError:
                print("Invalid input\nTry Again...\n")

def selectcustomer():
    try:
        while True:
            tempfield={'Customer ID':['Name','Age','Gender','DOB','Contact','Address','Marital Status']}
            tempfield2={'Customer ID':[['Account Number','Account Type','Balance','Branch','DOO',"Account Status\n'A' for active\n'D' for dormant"]]}
            ch0=int(input("What do you want:-\n1)Select customers by a category\n2)Select a customer\n3)Display account details of a customer\n4)Exit\n..."))
            if ch0==1:
                ch1=int(input("Enter your choice:-\n1)Search by name\n2)Search by gender\n3)Search by address\n4)Search by marital status\n..."))
                if ch1==1:
                    cname=input("Name:-")
                    Search(tempfield,Customers,0,cname)
                elif ch1==2:
                    mgen=input("Gender:-")
                    Search(tempfield,Customers,2,mgen)
                elif ch1==3:
                    madd=input("Address:-")
                    Search(tempfield,Customers,5,madd)
                elif ch1==4:
                    msta=input("Marital Status:-")
                    Search(tempfield,Customers,6,msta)
                else:
                    print("Invalid Choice\n")
            elif ch0==2:
                tempid=int(input("Enter customer id:-"))
                Search(tempfield,Customers,tempid)
            elif ch0==3:
                tempid=int(input("Enter customer id:-"))
                if tempid in Accounts:
                    tempfield2.setdefault(tempid,Accounts[tempid])
                    Displayall(tempfield2)
            elif ch0==4:
                print("Exiting...\n",'-'*100)
                break
            else:
                print("Invalid Choice\nTry again...\n")
    except ValueError:
            print("Invalid input\nTry Again...\n")


def Select(field):
    try:
        if field=='Staff':
            selectstaff()
        elif field=='Customers':
            selectcustomer()
        else:
            try:
                while True:
                    tempfield1={'Customer ID':['Name','Age','Gender','DOB','Contact','Address','Marital Status']}
                    tempfield2={'Customer ID':[['Account Number','Account Type','Balance','Branch','DOO',"Account Status\n'A' for active\n'D' for dormant"]]}
                    ch0=int(input("What do you want:-\n1)Display personal data\n2)Display account data\n3)Exit\n..."))
                    if ch0==1:
                        custid=int(input("Enter Customer ID:-"))
                        if custid in Customers:
                            tempfield1.setdefault(custid,Customers[custid])
                            Displayall(tempfield1)
                    elif ch0==2:
                        custid=int(input("Enter Customer ID:-"))
                        if custid in Accounts:
                            print(custid,'=',Accounts[custid])
                    elif ch0==3:
                        print("Exiting...\n",'-'*100)
                        break
                    else:
                        print("Invalid Choice\nTry again...\n")
            except ValueError:
                print("Invalid input\nTry Again...\n")
    except ValueError:
            print("Invalid input\nTry Again...\n")

def check(field,te_id):
    if te_id in field:
        return True
    else:
        print("No records found\n")
        return False
        
def Update(field,te_id,index,value):
    field[te_id][index]=value
    print("Updated successfully...\n")

def staff(field,field5=None):
    try:
        while True:
            ch2=int(input("What do you want to do\n1)Update name\n2)Update age\n3)Update gender\n4)Update DOB\n5)Update contact\n6)Update address\n7)Update designation\n8)Update branch\n9)Exit\n..."))
            if ch2==1:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newname=input("Name:-")
                    Update(Staff,tempid,0,newname)
            elif ch2==2:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newage=int(input("Age:-"))
                    Update(Staff,tempid,1,newage)
            elif ch2==3:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newgen=input("Gender:-")
                    Update(Staff,tempid,2,newgen)
            elif ch2==4:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newdob=input("DOB (DD/MM/YYYY):-")
                    Update(Staff,tempid,3,newdob)
            elif ch2==5:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newcon=input("Contact:-")
                    Update(Staff,tempid,4,newcon)
            elif ch2==6:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newadd=input("Address:-")
                    Update(Staff,tempid,5,newadd)
            elif ch2==7:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newdes=input("Designation:-")
                    Update(Staff,tempid,6,newdes)
            elif ch2==8:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newbr=input("Branch:-")
                    Update(Staff,tempid,7,newbr)
            elif ch2==9:
                print("Exiting...\n",'-'*100)
                break
            else:
                print("Invalid Choice\nTry Again...\n")
        if field5=='Admin':
            choice=int(input("Do you want to change access of a staff\n1)Yes\n2)No\n..."))
            if choice==1:
                tempid=int(input("Enter Staff ID:-"))
                if check(Staff,tempid):
                    newacc=input("Access:-")
                    Update(Staff,tempid,8,newacc)
    except ValueError:
        print("Invalid Input\n")

def customer():
    try:
        while True:
            ch2=int(input("What do you want to do\n1)Update name\n2)Update age\n3)Update gender\n4)Update DOB\n5)Update contact\n6)Update address\n7)Exit\n..."))
            if ch2==1:
                tempid=int(input("Enter Customer ID:-"))
                if check(Customers,tempid):
                    newname=input("Name:-")
                    Update(Customers,tempid,0,newname)
            elif ch2==2:
                tempid=int(input("Enter Customer ID:-"))
                if check(Customers,tempid):
                    newage=int(input("Age:-"))
                    Update(Customers,tempid,1,newage)
            elif ch2==3:
                tempid=int(input("Enter Customer ID:-"))
                if check(Customers,tempid):
                    newgen=input("Gender:-")
                    Update(Customers,tempid,2,newgen)
            elif ch2==4:
                tempid=int(input("Enter Customer ID:-"))
                if check(Customers,tempid):
                    newdob=input("DOB (DD/MM/YYYY):-")
                    Update(Customers,tempid,3,newdob)
            elif ch2==5:
                tempid=int(input("Enter Customer ID:-"))
                if check(Customers,tempid):
                    newcon=input("Contact:-")
                    Update(Customers,tempid,4,newcon)
            elif ch2==6:
                tempid=int(input("Enter Customer ID:-"))
                if check(Customers,tempid):
                    newadd=input("Address:-")
                    Update(Customers,tempid,5,newadd)
            elif ch2==7:
                print("Exiting...\n",'-'*100)
                break
            else:
                print("Invalid Choice\nTry Again...\n")
    except ValueError:
        print("Invalid Input\n")

def Modify(field,field4=None):
    while True:
        if field=='Staff':
            staff(field,field4)
            break
        elif field=='Customers':
            customer()
            break
        else:
            customer()
            break

def Delete(field):
    if field=='Staff':
        try:
            tempid=int(input("Enter Staff ID:-"))
            if tempid in Staff:
                remove=Staff.pop(tempid)
                print(tempid,':',remove,"has been deleted\n")
            else:
                print("Records doesn't exist\n")
        except ValueError:
            print("Invalid input\n")
    elif field=='Customers':
        try:
            tempid=int(input("Enter customer id:-"))
            if tempid in Customers:
                remove=Customers.pop(tempid)
                remove2=Accounts.pop(tempid,"No Account Found")
                print(tempid,':',remove,"has been deleted\n")
            else:
                print("Records doesn't exist\n")
        except ValueError:
            print("Invalid input\n")
    else:
        try:
            accno=int(input("Enter account number:-"))
            ke=None
            for key in Accounts:
                for val in Accounts[key]:
                    if val[0]==accno:
                        ke=key
            if ke:
                remove=Accounts.pop(ke)
                print(f"Account {accno} closed successfully!\n")
            else:
                print("Account not found\n")
        except ValueError:
            print("Invalid input\n")

def Menu(field1,field2,field3=None):
    try:
        if field2=='Client':
            print("Accessing Your Data...\n")
            while True:
                ch001=int(input("What do you want to do:-\n1)Create account\n2)Display personal details\n3)Display account\n4)Deposit Money\n5)Withdraw Money\n6)Check Balance\n7)Update account details\n8)Close account\n9)Exit\n..."))
                if ch001==1:
                    Add(field2)
                elif ch001==2:
                    tempid=int(input("Enter Customer ID"))
                    if tempid in Customers:
                        tempfield={'Customer ID':['Name','Age','Gender','DOB','Contact','Address','Marital Status']}
                        tempfield.setdefault(tempid,Customers[tempid])
                        Displayall(tempfield)
                elif ch001==3:
                    for i in Accounts:
                        print(i,'=',Accounts[i])
                elif ch001==4:
                    accno=int(input("Enter Account Number:-"))
                    for key in Accounts:
                        for val in Accounts[key]:
                            if val[0]==accno:
                                depo=float(input("Enter amount of money to be deposited:-"))
                                val[2]+=depo
                                print("Deposited Successfully!\n","Balance=",val[2])
                elif ch001==5:
                    accno=int(input("Enter Account Number:-"))
                    for key in Accounts:
                        for val in Accounts[key]:
                            if val[0]==accno:
                                withd=float(input("Enter amount of money to be withdrawn:-"))
                                val[2]-=withd
                                print("Withdrawn Successfully!\n","Balance=",val[2])
                elif ch001==6:
                    accno=int(input("Enter Account Number:-"))
                    for key in Accounts:
                        for val in Accounts[key]:
                            if val[0]==accno:
                                print("Balance=",val[2])
                elif ch001==7:
                    Modify(field2)
                elif ch001==8:
                    Delete(field2)
                elif ch001==9:
                    print("Exiting...\n",'-'*100)
                    break
                else:
                    print("Invalid Choice\n")
        elif field3=='Staff':
            print(f"Accessing {field2} Data...")
            while True:
                ch001=int(input(f"What do you want to do:-\n1)Display all data\n2)Update details\n3)Delete details\n4)Exit\n..."))
                if ch001==1:
                    Displayall(field1)
                elif ch001==2:
                    Modify(field3)
                elif ch001==3:
                    Delete(field3)
                elif ch001==4:
                    print("Exiting...\n",'-'*100)
                    break
                else:
                    print("Invalid Choice\n")
        else:
            print(f"Accessing {field2} Data...")
            while True:
                ch001=int(input(f"What do you want to do:-\n1)Add {field2} data\n2)Display all data\n3)Search {field2} details\n4)Update {field2} details\n5)Delete {field2} details\n6)Exit\n..."))
                if ch001==1:
                    Add(field2)
                elif ch001==2:
                    Displayall(field1)
                elif ch001==3:
                    Select(field2)
                elif ch001==4:
                    Modify(field2,field3)
                elif ch001==5:
                    Delete(field2)
                elif ch001==6:
                    print("Exiting...\n",'-'*100)
                    break
                else:
                    print("Invalid Choice\n")
    except ValueError:
        print("Invalid Input\n")

while True:
    try:
        ch=int(input("Enter a choice:-\n1)Admin\n2)Staff\n3)Customer\n4)Quit\n..."))
        if ch==1:
            N=3
            try:
                adid=int(input("Enter Admin ID:-"))
                if adid in Administrator:
                    while N>0:
                        adpa=input("Enter Password\nPress 'F' for forgot password:-")
                        if adpa==Administrator[adid]:
                            print("Accessing Admin...")
                            while True:
                                try:
                                    ch01=int(input("Which data do you want to access:-\n1)Staff\n2)Customer\n3)Exit\n..."))
                                    if ch01==1:
                                        Menu(Staff,'Staff','Admin')
                                    elif ch01==2:
                                        Menu(Customers,'Customers')
                                    elif ch01==3:
                                        print("Exiting...\n",'-'*100)
                                        N=0
                                        break
                                    else:
                                        print("Invalid Choice\n")
                                except ValueError:
                                    print("Invalid Input\n")
                        elif adpa.lower()=='f':
                            if adid in Staff:
                                fdob=input("Enter date of birth (DD/MM/YYYY):-")
                                if Staff[adid][3]==fdob and Staff[adid][8].lower() in 'ah':
                                    print("Your password is",Administrator[adid],'\n')
                                else:
                                    print("You are not authorised\n")
                            else:
                                print("No records found\n")
                        else:
                            N-=1
                            print("Wrong Password\n",N,"attempts left\n")
                else:
                    print("ID doesn't exist\n")
            except ValueError:
                    print("Invalid Input\n")
        elif ch==2:
            Menu(Customers,'Customers','Staff')
        elif ch==3:
            Menu(Customers,'Client')
        elif ch==4:
            print("Quitting the program...\n",'*'*100)
            break
        else:
            print("Invalid Choice\nTry Again...\n")
    except ValueError:
        print("Invalid Input\n")