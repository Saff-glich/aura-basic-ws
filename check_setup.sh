#!/usr/bin/env bash
set -eo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

failed=0
check() {
    local label=$1
    shift
    if "$@" >/dev/null; then
        printf '[OK] %s\n' "$label"
    else
        printf '[GAGAL] %s\n' "$label" >&2
        failed=1
    fi
}

source /etc/os-release
check "Ubuntu 22.04" test "$ID:$VERSION_ID" = ubuntu:22.04
for tool in git terminator colcon rosdep gazebo; do
    check "$tool" command -v "$tool"
done

check "ROS 2 Humble" test -r /opt/ros/humble/setup.bash
check "Workspace basic_ws dibina" test -r install/local_setup.bash
if (( failed != 0 )); then
    exit 1
fi
source /opt/ros/humble/setup.bash
source install/local_setup.bash
packages=$(ros2 pkg list)
for package in basic_examples basic_sim demo_nodes_cpp demo_nodes_py action_tutorials_cpp \
    gazebo_ros rviz2 rqt_graph teleop_twist_keyboard; do
    check "$package" grep -Fxq "$package" <<< "$packages"
done

check "Dependency workspace (rosdep)" rosdep check --from-paths src --ignore-src --rosdistro humble
exit "$failed"
