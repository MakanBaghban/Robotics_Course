import time
import serial
import numpy as np

arduino_data = serial.Serial('com3', 250000)
time.sleep(1)

toRad = np.pi/180.0
toDeg = 1/toRad

while True:
    
    while arduino_data.inWaiting() == 0:
        pass
    data_packet = arduino_data.readline()
    try:
        data_packet = str(data_packet, 'utf-8')
        split_packet = data_packet.split(" ")
        
        roll = float(split_packet[0])
        pitch = float(split_packet[1])
        yaw = float(split_packet[2])
        
        print(roll , pitch, yaw)

    except:
        pass
    