print ("currency_convertor")
print ("-"*15)
print()
print("1:DOLLAR TO PAKISTANI RUPESS")
print("2:DOLLAR TO INDIAN RUPESS")
print("3:DOLLAR TO CHINESS YUAN")
print("4:DOLLAR TO JAPANESS YEN")
print("5:DOLLAR TO RUSSIAN RUBIAL")
print("6:DOLLAR TO SAUDI RIYAL")
print("7:DOLLAR TO TURKISH LIRA")
print("8:DOLLAR TO UK POUND")
print("9:DOLLAR TO FRANC EURO")
print("10:DOLLAR TO KUWAIT DINAR")
print("-"*15)

def convertor_val(usd_val,rate,crunnacy_name):
    converted_val = usd_val*rate
    print(f"usd_val,{usd_val}")
    print(f"{converted_val}:{crunnacy_name}")
    print("-"*20)

choice = int (input("enter your choice 1:10: "))
usd= float(input("enter amount in usd: "))

if choice == 1:
   convertor_val (usd,283,"pakistani rupess")
elif choice == 2:
   convertor_val (usd,88,"indian rupess")
elif choice == 3:
   convertor_val (usd,7,"chiness yuan")
elif choice == 4:
   convertor_val (usd,154,"japaness yan")
elif choice == 5:
   convertor_val (usd,81,"russia rubal ")
elif choice == 6:
   convertor_val (usd,3.7,"sauidia riyal ")
elif choice == 7:
   convertor_val (usd,42," turkish liar ")
elif choice == 8:
   convertor_val (usd,0.76,"uk pound ")
elif choice == 9:
   convertor_val (usd,0.86,"france euro ")
elif choice == 10:
   convertor_val (usd,0.31,"kuwait dinar ")
else:
   print ("invalid choice select 1:10") 
print (" thanks for using crunncy convertor")