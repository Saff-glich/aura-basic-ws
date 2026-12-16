from setuptools import setup


setup(
    name='basic_examples',
    version='0.1.0',
    packages=['basic_examples'],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/basic_examples']),
        ('share/basic_examples', ['package.xml']),
    ],
    install_requires=['setuptools'],
    maintainer='AURA Workshop',
    maintainer_email='auraumpbot@todo.todo',
    description='Contoh Python untuk lab asas ROS 2.',
    license='Apache-2.0',
    entry_points={'console_scripts': [
        'hello_basic = basic_examples.hello_basic:main',
        'simple_publisher = basic_examples.simple_publisher:main',
        'simple_subscriber = basic_examples.simple_subscriber:main',
        'read_lidar = basic_examples.read_lidar:main',
        'read_odometry = basic_examples.read_odometry:main',
        'move_forward = basic_examples.move_forward:main',
        'stop_at_box = basic_examples.stop_at_box:main',
    ]},
)
