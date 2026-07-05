from setuptools import setup, find_packages

setup(
    name="nucleo",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        "console_scripts": [
            "nucleo=nucleo.interfaces.cli:main",
        ],
    },
)
