from glob import glob

from setuptools import setup

package_name = "bajie_moveit"

setup(
    name=package_name,
    version="0.1.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        ("share/" + package_name + "/config", glob("config/*")),
        ("share/" + package_name + "/launch", glob("launch/*.launch.py")),
        ("share/" + package_name + "/rviz", glob("rviz/*")),
        ("share/" + package_name + "/docs", glob("docs/*")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Hao Liu",
    maintainer_email="noreply@example.com",
    description="MoveIt 2 configuration and Cartesian xyz move CLI for the Bajie robot.",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "move_xyz = bajie_moveit.move_xyz:entrypoint",
            "execute_plan = bajie_moveit.execute_plan:main",
            "robot_state = bajie_moveit.robot_state:main",
            "fake_arm_controller = bajie_moveit.fake_arm_controller:main",
        ],
    },
)
