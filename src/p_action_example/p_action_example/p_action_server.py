import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from p_action_interfaces.action import GoToPoint
import math
import time

class GoToGoal(Node):
    def __init__(self):
        super().__init__("go_to_goal")
        self.publisher_ = self.create_publisher(Twist, "turtle1/cmd_vel", 10)
        
        velocity_callback_group = MutuallyExclusiveCallbackGroup()
        self.subscription = self.create_subscription(
            Pose,
            "turtle1/pose",
            self.pose_listener_callback,
            10,
            callback_group=velocity_callback_group,
        )
        
        action_callback_group = MutuallyExclusiveCallbackGroup()
        self.action_server = ActionServer(
            self,
            GoToPoint,
            "go_to_point",
            self.action_callback,
            callback_group=action_callback_group,
        )
        
        self.current_pose = Pose()
        # In the beginning, the turtle is happy where it is until it receives new instructions
        self.goal_reached = True
        self.velocity = Twist()  # 0 by default
        self.goal_x = 0.0
        self.goal_y = 0.0
        self.EPSILON_ERROR = 0.15

    def action_callback(self, goal_handle):
        self.get_logger().info('Executing goal...')
        if not self.goal_reached:
            print('got new goal before old one reached')
        
        # Set the goal
        self.goal_x = goal_handle.request.x
        self.goal_y = goal_handle.request.y
        
        feedback_msg = GoToPoint.Feedback()
        feedback_msg.pose = self.current_pose
        
        # While the goal is not reached, send feedback to the client
        diff_x = abs(self.current_pose.x - self.goal_x)
        diff_y = abs(self.current_pose.y - self.goal_y)
        
        while diff_x > self.EPSILON_ERROR or diff_y > self.EPSILON_ERROR:
            print('sending feedback')
            goal_handle.publish_feedback(feedback_msg)
            feedback_msg.pose = self.current_pose
            diff_x = abs(self.current_pose.x - self.goal_x)
            diff_y = abs(self.current_pose.y - self.goal_y)
            
            # Put only this thread to sleep for 1 second
            time.sleep(1)
        
        goal_handle.succeed()
        result = GoToPoint.Result()
        result.success = True
        self.goal_reached = True
        return result

    def pose_listener_callback(self, msg):
        self.current_pose = msg
        angle = 0.0
        delta = 0.0
        diff_x = abs(self.current_pose.x - self.goal_x)
        diff_y = abs(self.current_pose.y - self.goal_y)
        
        # Calculate the angle between the current pose and the goal pose
        # and rotate the robot towards the goal
        angle = math.atan2(self.goal_y - self.current_pose.y, self.goal_x - self.current_pose.x)
        delta = angle - self.current_pose.theta
        
        self.velocity.linear.x = 0.0
        distance = math.sqrt(diff_x * diff_x + diff_y * diff_y)
        
        if diff_x < self.EPSILON_ERROR and diff_y < self.EPSILON_ERROR:
            self.velocity.angular.z = 0.0
        elif delta < -0.02 or delta > 0.02:
            self.velocity.angular.z = delta * 0.5
        else:
            self.velocity.angular.z = 0.0
            self.velocity.linear.x = distance * 1.7
        
        # Once we have updated what we want to do, publish the velocity
        if self.velocity.linear.x != 0.0 or self.velocity.angular.z != 0.0:
            self.publisher_.publish(self.velocity)

def main(args=None):
    rclpy.init(args=args)
    go_to_goal = GoToGoal()
    executor = MultiThreadedExecutor()
    executor.add_node(go_to_goal)
    
    # Needed to run functions concurrently
    executor.spin()
    
    go_to_goal.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
