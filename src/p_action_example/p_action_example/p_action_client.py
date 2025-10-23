import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
import time
from p_action_interfaces.action import GoToPoint

class DrawSquareActionClient(Node):
    def __init__(self):
        super().__init__('draw_square_action_client')
        self._action_client = ActionClient(self, GoToPoint, 'go_to_point')
        
        a = 3.0  
        
        self.squares = [
            # First square: Bottom-left
	    [(5.0, 5.0), (5.0 - a, 5.0), (5.0 - a, 5.0 - a), (5.0, 5.0 - a), (5.0, 5.0)],
	    # Second square: Bottom-right
	    [(5.0, 5.0), (5.0, 5.0 - a), (5.0 + a, 5.0 - a), (5.0 + a, 5.0), (5.0, 5.0)],
	    # Third square: Top-right
	    [(5.0, 5.0), (5.0 + a, 5.0), (5.0 + a, 5.0 + a), (5.0, 5.0 + a), (5.0, 5.0)],
	    # Fourth square: Top-left
	    [(5.0, 5.0), (5.0, 5.0 + a), (5.0 - a, 5.0 + a), (5.0 - a, 5.0), (5.0, 5.0)],
		]
        self.current_square = 0  # square the robot is currently drawing
        self.current_step = 0  #point of the current square the robot is moving to.
        
    def send_goal(self):
  	# if all squares are finished  -> close the node
        if self.current_square >= len(self.squares):
            self.get_logger().info('Finished drawing all squares in 4 quadrants.')
            rclpy.shutdown()
            return
       #  Get current squre and step 
        x, y = self.squares[self.current_square][self.current_step]
        goal_msg = GoToPoint.Goal()
        goal_msg.x = x
        goal_msg.y = y
        
        self._action_client.wait_for_server()
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg, feedback_callback=self.feedback_callback
        )
        self._send_goal_future.add_done_callback(self.goal_response_callback)
        
    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return
        
        self.get_logger().info('Goal accepted :)')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        # if the goal was successful, update the current step +1 
        if result.success:
            self.current_step += 1
            # if the current_step is bigger or same with the length of current square, reset the 			current_step and add current_squre +1 
            if self.current_step >= len(self.squares[self.current_square]):
                self.current_step = 0
                self.current_square += 1
            self.send_goal()
        else:
            self.get_logger().info('Failed to reach goal.')
            rclpy.shutdown()
            
    def feedback_callback(self, feedback_msg):
        self.get_logger().info('Feedback: {0}'.format(feedback_msg.feedback.pose))

def main(args=None):
    rclpy.init(args=args)
    action_client = DrawSquareActionClient()
    action_client.send_goal()
    rclpy.spin(action_client)

if __name__ == '__main__':
    main()
