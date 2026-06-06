cmake_minimum_required(VERSION 3.8)
project(scorbot_gazebo)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY
    launch
    urdf
    meshes
    config
    worlds
    rviz
    scripts
  DESTINATION
    share/${PROJECT_NAME}
)
install(
  PROGRAMS
    scripts/cartesian_tracking_plotter.py
    scripts/cartesian_tracking_logger.py
    scripts/scorbot_trajectory_publisher.py
    scripts/scorbot_ik_publisher.py
    scripts/scorbot_joint_error_monitor.py
  DESTINATION
    lib/${PROJECT_NAME}
)
ament_package()