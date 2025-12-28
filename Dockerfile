FROM osrf/ros:jazzy-simulation

# ADD https://github.com/ros2/rmw_zenoh.git#jazzy /root/ros2_ws/src/rmw_zenoh

WORKDIR /root/ros2_ws
SHELL ["/bin/bash", "-c"]

COPY ./app /root/app

RUN \
    --mount=type=cache,target=/var/cache/apt,sharing=private \
    --mount=type=cache,target=/var/lib/apt,sharing=private \
    apt-get update \
    && apt-get install -y \
    ros-jazzy-rmw-zenoh-cpp \
    python3-venv \
    python3-pip

RUN \
    python3 -m venv /root/app/.venv \
    && /root/app/.venv/bin/python3 -m pip install --upgrade pip \
    && /root/app/.venv/bin/python3 -m pip install -r /root/app/requirements.txt
