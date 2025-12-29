# Quickstart Guide: ROS 2 Fundamentals for Humanoid Robot Control

## Overview
Quickstart guide for getting started with Module 1: The Robotic Nervous System (ROS 2). This guide will help you set up the documentation environment and begin exploring the ROS 2 fundamentals content.

## Prerequisites
- Node.js (v18 or higher)
- Git
- Basic understanding of command line tools
- For code examples: ROS 2 environment (Humble Hawksbill or later)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Install Dependencies
```bash
cd docs  # Navigate to the documentation directory
npm install
```

### 3. Start the Development Server
```bash
npm start
```

This will start the Docusaurus development server and open the documentation in your browser at http://localhost:3000.

## Module 1 Structure
The module is organized into three chapters:

### Chapter 1: ROS 2 Fundamentals
- ROS 2 architecture and DDS
- Nodes, topics, services, actions
- ROS 2 as a robotic nervous system

### Chapter 2: Python Control with rclpy
- Writing ROS 2 nodes in Python
- Publishing/subscribing to control topics
- Bridging AI agents to ROS controllers

### Chapter 3: Humanoid URDF Basics
- Purpose of URDF
- Links, joints, frames
- Visual vs collision models

## Running Code Examples
To run the Python code examples from the documentation:

1. Ensure you have a working ROS 2 environment installed (Humble Hawksbill or later)
2. Source your ROS 2 setup:
   ```bash
   source /opt/ros/humble/setup.bash  # or your ROS 2 distribution
   ```
3. Navigate to the example directory
4. Run the Python script:
   ```bash
   python3 example_script.py
   ```

## Contributing to Content
If you'd like to contribute to the documentation:

1. Create a new branch for your changes
2. Make your changes to the appropriate Markdown files in the `docs/docs/module-1/` directory
3. Test your changes by running the development server
4. Submit a pull request with your changes

## Troubleshooting
- If the development server doesn't start, ensure all dependencies are installed correctly
- If code examples don't work, verify your ROS 2 environment is properly configured
- For documentation issues, check the Markdown syntax and Docusaurus documentation