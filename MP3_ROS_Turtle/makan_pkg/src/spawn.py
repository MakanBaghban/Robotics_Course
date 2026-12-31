#!/usr/bin/python3

import rospy
from turtlesim.srv import Spawn
import math

def spawner(x, y, theta, name):
    rospy.wait_for_service("/spawn")
    rospy.init_node('client', anonymous=True)
    try:
        spawn_client = rospy.ServiceProxy('/spawn', Spawn)
        resp = spawn_client(x, y, theta, name)
        return resp
    except:
        print("Failed")

if __name__ == "__main__":
    try:
        print('Everything is fine')
        
        respond_1 = spawner(6.5, 5.2, (-30)*math.pi/180, 'turtle2')
        respond_2 = spawner(7.35, 4.7, (-60)*math.pi/180, 'turtle3')
        respond_3 = spawner(7.5, 3.7, (-90)*math.pi/180, 'turtle4')
        respond_4 = spawner(7.5, 2.7, (-90)*math.pi/180, 'turtle5')
        respond_5 = spawner(7.65, 1.7, (-60)*math.pi/180, 'turtle6')
        respond_6 = spawner(8.5, 1.2, (-30)*math.pi/180, 'turtle7')
        respond_7 = spawner(9.5, 0.9, (0)*math.pi/180, 'turtle8')
        respond_8 = spawner(6.5, 5.8, (30)*math.pi/180, 'turtle9')
        respond_9 = spawner(7.35, 6.3, (60)*math.pi/180, 'turtle10')
        respond_10 = spawner(7.5, 7.3, (90)*math.pi/180, 'turtle11')
        respond_11 = spawner(7.5, 8.3, (90)*math.pi/180, 'turtle12')
        respond_12 = spawner(7.65, 9.3, (60)*math.pi/180, 'turtle13')
        respond_13 = spawner(8.5, 9.8, (30)*math.pi/180, 'turtle14')
        respond_14 = spawner(9.5, 10.1, (0)*math.pi/180, 'turtle15')
        respond_15 = spawner(2.544445, 5.5, (0)*math.pi/180, 'turtle16')
        respond_16 = spawner(3.5, 5.2, (-30)*math.pi/180, 'turtle17')
        respond_17 = spawner(4.35, 4.7, (-60)*math.pi/180, 'turtle18')
        respond_18 = spawner(4.5, 3.7, (-90)*math.pi/180, 'turtle19')
        respond_19 = spawner(4.35, 2.7, (-120)*math.pi/180, 'turtle20')
        respond_20 = spawner(3.5, 2.2, (-150)*math.pi/180, 'turtle21')
        respond_21 = spawner(2.544445, 1.9, (-180)*math.pi/180, 'turtle22')
        respond_22 = spawner(1.6, 1.7, (90)*math.pi/180, 'turtle23')
        respond_23 = spawner(1.6, 2.7, (90)*math.pi/180, 'turtle24')
        respond_24 = spawner(1.6, 3.7, (90)*math.pi/180, 'turtle25')
        respond_25 = spawner(1.6, 4.7, (90)*math.pi/180, 'turtle26')
        respond_26 = spawner(1.6, 5.7, (90)*math.pi/180, 'turtle27')
        respond_27 = spawner(1.6, 6.7, (90)*math.pi/180, 'turtle28')
        respond_28 = spawner(1.6, 7.7, (90)*math.pi/180, 'turtle29')
        respond_29 = spawner(1.6, 8.7, (90)*math.pi/180, 'turtle30')
        respond_30 = spawner(1.6, 9.7, (90)*math.pi/180, 'turtle31')

        print(respond_1)
        print(respond_2)
        print(respond_3)
        print(respond_4)
        print(respond_5)
        print(respond_6)
        print(respond_7)
        print(respond_8)
        print(respond_9)
        print(respond_10)
        print(respond_11)
        print(respond_12)
        print(respond_13)
        print(respond_14)
        print(respond_15)
        print(respond_16)
        print(respond_17)
        print(respond_18)
        print(respond_19)
        print(respond_20)
        print(respond_21)
        print(respond_22)
        print(respond_23)
        print(respond_24)
        print(respond_25)
        print(respond_26)
        print(respond_27)
        print(respond_28)
        print(respond_29)
        print(respond_30)
    except:
        print('there is an error')
        pass
