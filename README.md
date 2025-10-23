# 🐢 ROS2 TurtleSim Action Project — Drawing Four Squares

> A ROS2 project that uses the **Action interface** to control the TurtleSim robot to draw four small squares forming a larger square pattern.  
> Conducted as part of the *Robot Operating System* course in the **Erasmus Mundus MIR Programme** at Université de Toulon.

---

## 🎯 Project Objective

The goal of this project was to understand and implement **ROS2 Actions**, a core communication mechanism used for long-running tasks in robot control.  
The TurtleSim robot was programmed to:
- Draw **four smaller squares** around a central point (5, 5)
- Return to the starting position after each square
- Use **ROS2 Actions** for goal feedback and execution monitoring

This project demonstrates the use of **client–server architecture** for controlling robot behavior asynchronously.

---

## 📂 Repository Structure

| Path | Description |
|------|--------------|
| **src/** | Contains all ROS2 source code for the project |
| **Result_Picture_hyejoo_kwon.png** | Final result showing the four drawn squares |
| **Ros2_Assignment_Report.pdf** | Full assignment report (3 pages) — design, results, and discussion |
| **README.md** | Project overview and usage guide (this file) |

---

## 🧩 How It Works

1. **Action Server**
   - Implements the logic to move the turtle toward a target point (`GoToPoint` action).
   - Provides feedback to the client during execution.

2. **Action Client**
   - Sends sequential goal coordinates for each corner of a square.
   - Waits for feedback and result before sending the next goal.
   - Repeats this process to draw four squares in different quadrants.

3. **Execution Flow**
   - Draws bottom-left square  
   - Draws bottom-right square  
   - Draws top-right square  
   - Draws top-left square  
   - Returns to center `(5, 5)` after each square

---

## ⚙️ Key Parameters

| Variable | Description | Example Value |
|-----------|--------------|----------------|
| `a` | Side length of each small square | 3.0 |
| `start_point` | Starting coordinate | (5.0, 5.0) |
| `squares` | List of square corner coordinates | Defined for 4 quadrants |
| `current_square` | Tracks which square is being drawn | 0–3 |
| `current_step` | Tracks which corner of the square | 0–4 |

---

## 🧠 Features

- ✅ Fully functional **ROS2 Action interface**  
- ✅ Uses **goal feedback** and **result callbacks**  
- ✅ Logs robot status at every step  
- ✅ Returns to the starting point after each shape  
- ✅ Clean modular code using OOP principles  

---

## 📊 Result

After execution, the turtle successfully drew **four smaller squares**, forming a larger one with twice the size.  
The movement was accurate, with minimal simulator errors due to numerical precision.

| Output | Description |
|--------|--------------|
| ![Result Image](Result_Picture_hyejoo_kwon.png) | The turtle completed four squares using ROS2 actions |

---

## 🧠 Learning Outcomes

| Concept | Understanding Gained |
|----------|----------------------|
| **ROS2 Actions** | How to structure long-running robot tasks using goal, feedback, and result messages |
| **Client–Server Architecture** | Communication between action client and server |
| **TurtleSim Control** | Basic movement and path planning in simulation |
| **Python ROS2 Nodes** | Writing and running nodes using `rclpy` |
| **Task Sequencing** | Managing multi-step behaviors with state tracking |

---

## 🚀 How to Run

```bash
# 1. Source your ROS2 workspace
source install/setup.bash

# 2. Run the Action Server
ros2 run p_action_example p_action_server

# 3. Run the Action Client
ros2 run p_action_example p_action_client
