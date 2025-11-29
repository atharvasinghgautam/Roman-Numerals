
user_input=int(input("Enter a number from 1 to 10: "))
def convertor(user_input):
    roman_numerals={1:"I",2:"II",3:"III",4:"IV",5:"V",6:"VI",7:"VII",8:"VIII",9:"IX",10:"X"}
    if user_input==1:
        print(roman_numerals[1])
    elif user_input==2:
        print(roman_numerals[2])
    elif user_input==3:
        print(roman_numerals[3])
    elif user_input==4:
        print(roman_numerals[4])
    elif user_input==5:
        print(roman_numerals[5])
    elif user_input==6:
        print(roman_numerals[6])
    elif user_input==7:
        print(roman_numerals[7])
    elif user_input==8:
        print(roman_numerals[8])
    elif user_input==9:
        print(roman_numerals[9])
    elif user_input==10:
        print(roman_numerals[10])
    else:
        print("Please try again")

convertor(user_input)