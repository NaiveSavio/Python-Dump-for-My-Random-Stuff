import time
import random
import keyboard

kekw = 0
amount = 0
gbStart = False

print("Start gambling!")




def Gamble():

    while gbStart == True:
        kekw = random.randint(1,10)
        print(kekw)                             
       #amount += 1
        time.sleep(1)
        return




while True:        
    if keyboard.is_pressed("p"):
        print("put funny sound here please")
        time.sleep(0.6)
    
    if keyboard.is_pressed("space"): 
        gbStart = True
        Gamble()
        gbStart = False

    if keyboard.is_pressed("m"):
        pass

 


            
