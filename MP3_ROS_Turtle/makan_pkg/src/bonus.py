#!/usr/bin/python3

import rospy
from geometry_msgs.msg import Twist
import sys
import pygame

rospy.init_node('move_node', anonymous=True)

pygame.init()
screen = pygame.display.set_mode((200, 200))


def handle_key_event(event):
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_UP:
            move.linear.x = 2.0
            move.angular.z = 0.0
        elif event.key == pygame.K_DOWN:
            move.linear.x = -2.0
            move.angular.z = 0.0
        elif event.key == pygame.K_LEFT:
            move.linear.x = 0.0
            move.angular.z = -2.0
        elif event.key == pygame.K_RIGHT:
            move.linear.x = 0.0
            move.angular.z = 2.0
    elif event.type == pygame.KEYUP:
        move.linear.x = 0.0
        move.angular.z = 0.0

pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
move = Twist()

def main():
    rate = rospy.Rate(10)

    while not rospy.is_shutdown():
        for event in pygame.event.get():
            handle_key_event(event)

        pub.publish(move)
        rate.sleep()


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
    finally:
        pygame.quit()
        sys.exit()
