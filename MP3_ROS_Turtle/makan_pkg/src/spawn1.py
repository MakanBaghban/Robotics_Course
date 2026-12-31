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
        respond_4 = spawner(7.35, 2.7, (-120)*math.pi/180, 'turtle5')
        respond_5 = spawner(6.5, 2.2, (-150)*math.pi/180, 'turtle6')
        respond_6 = spawner(5.544445, 1.9, (-180)*math.pi/180, 'turtle7')
        respond_7 = spawner(4.6, 1.7, (90)*math.pi/180, 'turtle8')
        respond_8 = spawner(4.6, 2.7, (90)*math.pi/180, 'turtle9')
        respond_9 = spawner(4.6, 3.7, (90)*math.pi/180, 'turtle10')
        respond_10 = spawner(4.6, 4.7, (90)*math.pi/180, 'turtle11')
        respond_11 = spawner(4.6, 5.7, (90)*math.pi/180, 'turtle12')
        respond_12 = spawner(4.6, 6.7, (90)*math.pi/180, 'turtle13')
        respond_13 = spawner(4.6, 7.7, (90)*math.pi/180, 'turtle14')
        respond_14 = spawner(4.6, 8.7, (90)*math.pi/180, 'turtle15')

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
    except:
        print('there is an error')
        pass
