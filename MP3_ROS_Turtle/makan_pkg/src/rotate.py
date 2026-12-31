#!/usr/bin/python3

import rospy
from turtlesim.srv import Spawn
import math
from geometry_msgs.msg import Twist
PI = 3.14159265358979


def spawner(x, y, theta, name):
    rospy.wait_for_service("/spawn")
    try:
        spawn_client = rospy.ServiceProxy('/spawn', Spawn)
        resp = spawn_client(x, y, theta, name)
        return resp
    except:
        print("Failed")


def rotate():
    rospy.init_node('rotating_node', anonymous=True)
    velocity_publisher1 = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    velocity_publisher2 = rospy.Publisher('/turtle2/cmd_vel', Twist, queue_size=10)
    velocity_publisher3 = rospy.Publisher('/turtle3/cmd_vel', Twist, queue_size=10)
    velocity_publisher4 = rospy.Publisher('/turtle4/cmd_vel', Twist, queue_size=10)
    velocity_publisher5 = rospy.Publisher('/turtle5/cmd_vel', Twist, queue_size=10)
    velocity_publisher6 = rospy.Publisher('/turtle6/cmd_vel', Twist, queue_size=10)
    velocity_publisher7 = rospy.Publisher('/turtle7/cmd_vel', Twist, queue_size=10)
    velocity_publisher8 = rospy.Publisher('/turtle8/cmd_vel', Twist, queue_size=10)
    velocity_publisher9 = rospy.Publisher('/turtle9/cmd_vel', Twist, queue_size=10)
    velocity_publisher10 = rospy.Publisher('/turtle10/cmd_vel', Twist, queue_size=10)
    velocity_publisher11 = rospy.Publisher('/turtle11/cmd_vel', Twist, queue_size=10)
    velocity_publisher12 = rospy.Publisher('/turtle12/cmd_vel', Twist, queue_size=10)
    velocity_publisher13 = rospy.Publisher('/turtle13/cmd_vel', Twist, queue_size=10)
    velocity_publisher14 = rospy.Publisher('/turtle14/cmd_vel', Twist, queue_size=10)
    velocity_publisher15 = rospy.Publisher('/turtle15/cmd_vel', Twist, queue_size=10)
    velocity_publisher16 = rospy.Publisher('/turtle16/cmd_vel', Twist, queue_size=10)
    velocity_publisher17 = rospy.Publisher('/turtle17/cmd_vel', Twist, queue_size=10)
    velocity_publisher18 = rospy.Publisher('/turtle18/cmd_vel', Twist, queue_size=10)
    velocity_publisher19 = rospy.Publisher('/turtle19/cmd_vel', Twist, queue_size=10)
    velocity_publisher20 = rospy.Publisher('/turtle20/cmd_vel', Twist, queue_size=10)
    velocity_publisher21 = rospy.Publisher('/turtle21/cmd_vel', Twist, queue_size=10)
    velocity_publisher22 = rospy.Publisher('/turtle22/cmd_vel', Twist, queue_size=10)
    velocity_publisher23 = rospy.Publisher('/turtle23/cmd_vel', Twist, queue_size=10)
    velocity_publisher24 = rospy.Publisher('/turtle24/cmd_vel', Twist, queue_size=10)
    velocity_publisher25 = rospy.Publisher('/turtle25/cmd_vel', Twist, queue_size=10)
    velocity_publisher26 = rospy.Publisher('/turtle26/cmd_vel', Twist, queue_size=10)
    velocity_publisher27 = rospy.Publisher('/turtle27/cmd_vel', Twist, queue_size=10)
    velocity_publisher28 = rospy.Publisher('/turtle28/cmd_vel', Twist, queue_size=10)
    velocity_publisher29 = rospy.Publisher('/turtle29/cmd_vel', Twist, queue_size=10)
    velocity_publisher30 = rospy.Publisher('/turtle30/cmd_vel', Twist, queue_size=10)
    velocity_publisher31 = rospy.Publisher('/turtle31/cmd_vel', Twist, queue_size=10)
    
    vel_msg = Twist()
    clockwise = True

    speed = 35
    angular_speed = speed * 2 * PI / 360

    vel_msg.linear.x = 0
    vel_msg.linear.y = 0
    vel_msg.linear.z = 0
    vel_msg.angular.x = 0
    vel_msg.angular.y = 0

    if clockwise:
        vel_msg.angular.z = -abs(angular_speed)
    else:
        vel_msg.angular.z = abs(angular_speed)

    while not rospy.is_shutdown():
        velocity_publisher1.publish(vel_msg)
        velocity_publisher2.publish(vel_msg)
        velocity_publisher3.publish(vel_msg)
        velocity_publisher4.publish(vel_msg)
        velocity_publisher5.publish(vel_msg)
        velocity_publisher6.publish(vel_msg)
        velocity_publisher7.publish(vel_msg)
        velocity_publisher8.publish(vel_msg)
        velocity_publisher9.publish(vel_msg)
        velocity_publisher10.publish(vel_msg)
        velocity_publisher11.publish(vel_msg)
        velocity_publisher12.publish(vel_msg)
        velocity_publisher13.publish(vel_msg)
        velocity_publisher14.publish(vel_msg)
        velocity_publisher15.publish(vel_msg)
        velocity_publisher16.publish(vel_msg)
        velocity_publisher17.publish(vel_msg)
        velocity_publisher18.publish(vel_msg)
        velocity_publisher19.publish(vel_msg)
        velocity_publisher20.publish(vel_msg)
        velocity_publisher21.publish(vel_msg)
        velocity_publisher22.publish(vel_msg)
        velocity_publisher23.publish(vel_msg)
        velocity_publisher24.publish(vel_msg)
        velocity_publisher25.publish(vel_msg)
        velocity_publisher26.publish(vel_msg)
        velocity_publisher27.publish(vel_msg)
        velocity_publisher28.publish(vel_msg)
        velocity_publisher29.publish(vel_msg)
        velocity_publisher30.publish(vel_msg)
        velocity_publisher31.publish(vel_msg)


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
        rotate()

    except rospy.ROSInterruptException:
        pass
