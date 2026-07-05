from setuptools import setup, find_packages

setup(
    name="biblioteca",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        "console_scripts": [
            "biblioteca=biblioteca.interfaces.cli:main",
        ],
    },
)
