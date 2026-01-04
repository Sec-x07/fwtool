from setuptools import setup, find_packages

setup(
    name="fw",
    version="0.1.0",
    packages=find_packages(),
    install_requires=["rich", "PyYAML"],
    entry_points={
        "console_scripts": [
            "fw=fwtool.cli:main"
        ]
    },
)
