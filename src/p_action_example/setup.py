from setuptools import find_packages, setup

package_name = 'p_action_example'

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
    maintainer='joo',
    maintainer_email='joo@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'p_action_server = p_action_example.p_action_server:main',
            'p_action_client = p_action_example.p_action_client:main'
        ],
    },
)
