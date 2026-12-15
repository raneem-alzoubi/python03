#!/usr/bin/env python3
user_input= int (input("Enter a number less than 25 :"))
if user_input <= 25:
    while user_input <= 25:
        print(f"Inside the loop, my variable is {user_input}")
        user_input += 1
else:
    print("Error")
