from setuptools import find_packages, setup

package_name = 'ras_topics'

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
    maintainer='ras220',
    maintainer_email='shanicdronyt@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'publisher_string = ras_t<pics.publisher:main',
            'publisher_int = ras_topics.number_publisher:main',
            'publisher_vector = ras_topics.publisher_vector:main',
            'suscriber_string = ras_topics.suscriber:main',
            'suscriber_int = ras_topics.number_suscriber:main',
            'suscriber_uppercase = ras_topics.uppercase_suscriber:main',
            'suscriber_magnitude = ras_topics.suscriber_magnitude:main'
        ],
    },
)
