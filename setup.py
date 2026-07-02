from setuptools import setup

setup(
    name="readme-gen-cli",
    version="1.0.0",
    py_modules=["readmegen"],
    entry_points={
        "console_scripts": [
            "readme-gen=readmegen:main",
        ],
    },
    author="Your Name",
    description="An interactive terminal markdown scaffolder for developers.",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
    ],
)
