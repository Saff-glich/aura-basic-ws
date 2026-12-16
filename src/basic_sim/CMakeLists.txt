cmake_minimum_required(VERSION 3.8)
project(basic_sim)

find_package(ament_cmake REQUIRED)
install(DIRECTORY launch rviz urdf worlds
  DESTINATION share/${PROJECT_NAME}
  PATTERN "__pycache__" EXCLUDE
)
install(PROGRAMS scripts/drive_watchdog.py DESTINATION lib/${PROJECT_NAME})
ament_package()
