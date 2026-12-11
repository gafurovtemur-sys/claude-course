num1 = float(input("Vedite pervoe chislo: "))
num2 = float(input("Vedite vtoroe chislo: "))
operation = input ("Vedite operasiyu: ")
if operation == "+":
    print ("Rezultat:", num1+num2 )
elif operation == "-":
    print ("Rezultat:", num1-num2 )
elif operation == "*":
    print ("Rezultat:", num1*num2 )
elif operation == "/":
    if num2 == 0:
        print ("Na 0 delit nelzya ")
    else:
        print ("Rezultat:", num1/num2 )
else:
 print("Неизвестная операция")