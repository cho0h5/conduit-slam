import os
from setuptools import find_packages, setup
from glob import glob

package_name = 'conduit_slam'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='younghoc',
    maintainer_email='younghoc@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'pointcloud_rotator = conduit_slam.pointcloud_rotator:main',
            'imu_tf_publisher = conduit_slam.imu_tf_publisher:main',
            'image_rotator = conduit_slam.image_rotator:main',
        ],
    },
)
