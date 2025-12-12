from setuptools import find_packages, setup

package_name = 'juseong_homework2_pkg'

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
    maintainer='juseong',
    maintainer_email='juseong@todo.todo',
    description='Homework 2 Package for Juseong',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'server = juseong_homework2_pkg.server:main',
            'client = juseong_homework2_pkg.client:main',
        ],
    },
)
