# tb3_gezgin_py

ROS 2 Humble ve TurtleBot3 (`burger`) kullanarak `turtlebot3_world` haritasında 5 ayrı noktaya sırayla otonom gezinme (Nav2 + `nav2_simple_commander`) ödevi.

## 1. SLAM ile Harita Çıkarma
```bash
# Terminal 1 - Gazebo
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# Terminal 2 - Cartographer SLAM
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True

# Terminal 3 - Klavye ile sürüş
ros2 run turtlebot3_teleop teleop_keyboard

# Terminal 4 - Haritayı kaydetme
ros2 run nav2_map_server map_saver_cli -f ~/map
```

## 2. Paketi Derleme
```bash
cd ~/turtlebot3_ws
colcon build --packages-select tb3_gezgin_py
source install/setup.bash
```

## 3. Nav2 ile Beş Noktaya Gezinme
```bash
# Terminal 1 - Gazebo
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

# Terminal 2 - Nav2 ve RViz2
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$HOME/map.yaml

# Terminal 3 - 5 noktaya gezinme düğümü
ros2 run tb3_gezgin_py gezgin --ros-args --params-file ~/turtlebot3_ws/src/tb3_gezgin_py/config/noktalar.yaml
```

## 4. Paket İçeriği
- `tb3_gezgin_py/gezgin.py`: Parametre dosyasından 5 hedefi okuyup Nav2 ile gezen ve her varış sonucunu yazdıran düğüm.
- `config/noktalar.yaml`: 5 hedef noktanın `(x, y, yaw)` koordinatları.
- `maps/map.pgm` ve `maps/map.yaml`: SLAM ile çıkarılan harita dosyaları.

## 5. RViz2 Ekran Görüntüsü
<img src="rviz2_ekran_goruntusu.png" width="700">

