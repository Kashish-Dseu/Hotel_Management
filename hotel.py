import pandas as pd
import matplotlib.pyplot as plt
def menu():
     print()
     print("************************************************************************")
     print("This is hotel management system project")
     print("1. About the project")
     print("2. Show all the costumer details")
     print("3. Show details of costumer details with new column name")
     print("4. Show costumer details by name")
     print("5. Show types of room available")
     print("6. Ask costumer choice of room and calculate charges accordingly")
     print("7. Rent increment")
     print("8. List the charges table laundry")
     print("9. Show laundry bills")
     print("10. Show menu of hotel")
     print("11. resturant bill")
     print("12. Exit")
     print("************************************************************************")
menu()
def about():
  print("This project is developed by 'kashish tilwani' on 'hotel management system'. "
            "It contain 17 options"
           "In this project,4 csv files are used costumers, laundry, room type,resturants")
def no_index():
  print("display costumer details")
  print()
  df= pd.read_csv("C:/Users/Admin/Documents/mukesh.csv", index_col=0)
  df.drop('Unnamed: 5', axis=1, inplace=True)
  print(df)
def new_column():
  df= pd.read_csv("C:/Users/Admin/Documents/mukesh.csv")
  df.drop('Unnamed: 5', axis=1, inplace=True)
  df.columns = ["cost_name","residence","mobile no.","day of arrival","day of departure"]                                                        
  print(df)
def sort_costumer():
  df= pd.read_csv("C:/Users/Admin/Documents/mukesh.csv")
  df.drop('Unnamed: 5', axis=1, inplace=True)
  df= df.sort_values("NAME")
  print(df)
def show_roomtype():
  columns = ["roomtype", "totalroom","rent"]
  df= pd.read_csv("C:/Users/Admin/Documents/roomtype.csv",usecols= columns)
  print(df)
  plt.bar(df.roomtype,df.totalroom)
  plt.bar(df.roomtype,df.rent)
  plt.show()
  plt.show()
def roomrent():
  print("room include 1 double bed, television, 1 double door cupboard, 2 sofa, attached washroom")
  print("we have following room for you")
  print("1. single room rupees 2000 per night")
  print("2. double room rupees 3000 per night")
  print("3. triple room rupees 4000 per night")
  print("4. king size room rupees 7000 per night")
  x=int(input("enter your choice"))
  n=int(input("enter no. of days stay"))
  if x==1:
    print("you have chosen single room")
    s=2000*n
  elif x==2:
    print("you have chosen double room")
    s=3000*n
  elif x==3:
    print("you have chosen triple room")
    s=4000*n
  elif x==4:
    print("you have chosen king size room")
    s=7000*n
  else:
    print("please choose room")
  print("your room rent is",s,"\n thank you visit again")
def rent_int():
  df= pd.read_csv("C:/Users/Admin/Documents/roomtype.csv",index_col=0)
  print(df)
  print("increase rent by Rs. 500")
  print()
  df["rent"]+=500
  print(df)
def laundry():
  columns = ["Item","Price"]
  df= pd.read_csv("C:/Users/Admin/Documents/laundry.csv",usecols= columns)
  print()
  print(df)
  plt.bar(df.Item,df.Price)
  plt.show()
def ibill():
  print("1. shirt Rs. 75 per piece")
  print("2. trouser Rs. 100 per piece")
  print("3. suit Rs. 150 per piece")
  print("4. saree Rs. 200 per piece")
  print("5. other Rs. 300 per piece")
  x=int(input("enter your choice"))
  n=int(input("enter no. of clothes"))
  if x==1:
    s=75*n
  elif x==2:
    s=100*n
  elif x==3:
    s=150*n
  elif x==4:
    s=200*n
  elif x==5:
    s=300*n
  else:
    print("plese choose the piece of cloth")
  print("your laundry charges are Rs.",s,"\n")
def show_resturant():
  print("menu")
  columns = ["item","price"]
  df= pd.read_csv("C:/Users/Admin/Documents/RESTUARANT.csv",usecols= columns) 
  print(df)
  plt.bar(df.item,df.price)
  plt.show()
def res_bill():
  df= pd.read_csv("C:/Users/Admin/Documents/RESTUARANT.csv",index_col=0)
  print(df)
  c=int(input("enter your choice"))
  d=int(input("enter quantity"))
  if c==1:
    s=20*d
  elif c==2:
    s=50*d
  elif c==3:
    s=250*d
  elif c==4:
    s=150*d
  elif c==5:
    s=75*d
  elif c==6:
    s=90*d
  else:
    print("please choose item")
  print("your bill is Rs.",s,"\n")
for a in range(1,50,1):
  a=int(input("enter your choice"))
  if a==1:
    about()
  elif a==2:
    no_index()
  elif a==3:
    new_column()
  elif a==4:
    sort_costumer()
  elif a==5:
    show_roomtype()
  elif a==6:
    roomrent()
  elif a==7:
    rent_int()
  elif a==8:
    laundry()
  elif a==9:
    ibill()
  elif a==10: 
    show_resturant()
  elif a==11:
    res_bill()
  elif a==12:
    exit()
  else: 
    print("please choose any one option")
