# -*- coding: utf-8 -*-
"""
Created on Sun Mar  8 08:18:24 2026

@author: micha
"""

"""
The purpose of this script is to calculate speed, distance and time and it uses a seperate function to
do so. The functions are 'calculate_speed', 'calculate_time' and 'calculate_distance'.
There is also a fourth function that is called 'menu' that prompts the user to choose what they want
to calculate.  
"""

def menu():
        
        choice = input(
            "Choose a calculation:\n"
            "For speed type - S\n"
            "For time type - T\n"
            "For distance type - D\n"
            "Q - Quit\n"
            "Enter choice: "
        ).upper()
    
        if choice == "S":
            print('Calculate the speed below:')
            calculate_speed()
        elif choice == "T":
            print('Calculate the time below:')
            calculate_time()
        elif choice == "D":
            print('Calculate the distance:')
            calculate_distance()
        elif choice == "Q":
            print('You have quit the programme')
            return
        else:
            print("Invalid option")

def calculate_speed():
    
    distance = float(input('Please enter the distance (km): '))
    time = float(input('Please enter the time (hours): '))
    
    speed = distance / time

    print(f'Your average speed travelled over {distance}km was {speed}km/h')

def calculate_time():
    distance = float(input('Please enter the distance (km): '))
    speed = float(input('Please enter the speed (km/h): '))
    
    time = distance / speed
    
    print(f'The time it took to travel {distance}km at {speed}km/h was {time} hours')

def calculate_distance():
    
    speed = float(input('Please enter the speed (km/h): '))
    time = float(input('Please enter the time (hours): '))
    
    distance = speed * time
    
    print(f'The distance travelled at {speed}km/h over {time} hours was {distance}km')

if __name__ == "__main__":
    menu()
