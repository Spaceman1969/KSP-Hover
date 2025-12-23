from time import sleep
from os import system

from keyboard import is_pressed as key_pressed
import krpc
from k import *

ksp = krpc.connect(name="main.py")
vessel = ksp.space_center.active_vessel
telem = vessel.flight(vessel.surface_reference_frame)
desired_altitude = 0.0
last_altitude = 0.0

system("cls")
print("")
timer = 0.0
dt = 0.03
quit = False

def get_max_speed(dA):
    max_speed = 0.0
    if dA >= 100.0:
        max_speed = 80.0
    elif dA >= 80.0:
        max_speed = 50.0
    elif dA >= 50.0:
        max_speed = 30.0
    elif dA >= 30.0:
        max_speed = 15.0
    elif dA >= 15.0:
        max_speed = 5.0
    elif dA >= 10.0:
        max_speed = 3.0
    elif dA >= 5.0:
        max_speed = 2.0
    elif dA >= 2.0:
        max_speed = 1.0
    else:
        max_speed = 0.5
    return max_speed
        

def flight_comp(controller, current_altitude, desired_altitude):
    dA = desired_altitude - current_altitude
    
    if dA >= 0.0:
        if speed >= get_max_speed(dA):
            controller.throttle = 0.1
        else:
            controller.throttle = 1.0
    else:
        if speed >= -get_max_speed(-dA):
            controller.throttle = 0.2
        else:
            controller.throttle = 1.0
    
    
# main program loop
while not quit:
    current_altitude = telem.surface_altitude
    speed = (current_altitude - last_altitude)/dt

    if key_pressed('ESC'):
        cursor_move(8, 'down')
        quit = True
    elif key_pressed('1'):
        desired_altitude += 50
        sleep(0.5)
    elif key_pressed('2'):
        desired_altitude -= 50
        sleep(0.5)
    else:
        print( "|------------------------------------->  ")
        print(f"| Flight Computer for {vessel.name} ")
        print( "|------------------------------------->  ")
        print(f"| Timer: {timer:.1f}s")
        print(f"| Throttle: {vessel.control.throttle * 100:.0f} %   ")
        print(f"| Altitude: {telem.surface_altitude:.0f} m   ")
        print(f"| Desired: {desired_altitude:.0f} m   ")
        print(f"| Speed: {speed:.0f} m/s   ")
        cursor_move(9, 'up')
        
        flight_comp(vessel.control, current_altitude, desired_altitude)
    
    last_altitude = current_altitude
    sleep(dt)
    timer += dt