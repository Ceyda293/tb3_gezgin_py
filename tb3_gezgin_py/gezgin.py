import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def hedef_olustur(nav, x, y, yaw):
    hedef = PoseStamped()
    hedef.header.frame_id = 'map'
    hedef.header.stamp = nav.get_clock().now().to_msg()
    hedef.pose.position.x = float(x)
    hedef.pose.position.y = float(y)
    hedef.pose.position.z = 0.0
    hedef.pose.orientation.z = math.sin(float(yaw) / 2.0)
    hedef.pose.orientation.w = math.cos(float(yaw) / 2.0)
    return hedef


class GezginParam(Node):
    def __init__(self):
        super().__init__('gezgin')
        self.declare_parameter('noktalar_x', [0.5, 1.45, 1.45, 2.55, 2.55])
        self.declare_parameter('noktalar_y', [0.0, 0.0, 1.0, 1.0, 0.0])
        self.declare_parameter('noktalar_yaw', [0.0, 1.57, 0.0, -1.57, 3.14])

    def noktalari_al(self):
        xs = self.get_parameter('noktalar_x').value
        ys = self.get_parameter('noktalar_y').value
        yaws = self.get_parameter('noktalar_yaw').value
        return list(zip(xs, ys, yaws))


def main(args=None):
    rclpy.init(args=args)

    param_node = GezginParam()
    noktalar = param_node.noktalari_al()

    nav = BasicNavigator()

    # Robotun haritadaki baslangic konumu (0, 0, 0)
    baslangic = hedef_olustur(nav, 0.0, 0.0, 0.0)
    nav.setInitialPose(baslangic)

    print('Nav2 aktif olana kadar bekleniyor...')
    nav.waitUntilNav2Active()
    print(f'Nav2 hazir! Toplam {len(noktalar)} noktaya gidilecek.\n')

    for i, (x, y, yaw) in enumerate(noktalar, start=1):
        print(f'[{i}/{len(noktalar)}] Hedefe gidiliyor -> x={x}, y={y}, yaw={yaw}')
        hedef = hedef_olustur(nav, x, y, yaw)
        nav.goToPose(hedef)

        while not nav.isTaskComplete():
            pass

        sonuc = nav.getResult()
        if sonuc == TaskResult.SUCCEEDED:
            print(f'[{i}/{len(noktalar)}] SONUC: BASARILI (hedefe ulasildi)\n')
        elif sonuc == TaskResult.CANCELED:
            print(f'[{i}/{len(noktalar)}] SONUC: IPTAL EDILDI\n')
        elif sonuc == TaskResult.FAILED:
            print(f'[{i}/{len(noktalar)}] SONUC: BASARISIZ (hedefe ulasilamadi)\n')
        else:
            print(f'[{i}/{len(noktalar)}] SONUC: BILINMEYEN DURUM ({sonuc})\n')

    print('Tum noktalar tamamlandi.')
    param_node.destroy_node()
    nav.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
