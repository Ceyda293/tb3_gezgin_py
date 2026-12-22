import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'tb3_gezgin_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
        (os.path.join('share', package_name, 'maps'), glob('maps/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ceyda',
    maintainer_email='ceyda@example.com',
    description='ROS 2 TurtleBot3 odevi: haritada bes noktaya gezinme',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'gezgin = tb3_gezgin_py.gezgin:main',
        ],
    },
)
