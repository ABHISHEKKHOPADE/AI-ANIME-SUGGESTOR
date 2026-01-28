from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="anime-recommender",
    version="0.1.0",
    author="Abhishek",
    packages=find_packages(),
    install_requires=requirements,
)
