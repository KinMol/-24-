from setuptools import find_packages, setup

package_name = 'demo_python_sub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='kin',
    maintainer_email='kin@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'my_sub_node = demo_python_sub.my_sub_node:main',
            'image_sub_node = demo_python_sub.image_sub_node:main'

        ],
    },
)
