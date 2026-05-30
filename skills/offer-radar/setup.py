from setuptools import setup, find_packages

setup(
    name="offer-radar",
    version="0.1.0",
    description="招聘邮件公司/人物快速调查工具",
    author="annesheartrecord",
    python_requires=">=3.8",
    packages=find_packages(),
    install_requires=[
        "click>=8.0",
        "requests>=2.28",
        "PyYAML>=6.0",
    ],
    entry_points={
        "console_scripts": [
            "offer-radar=offer_radar.cli:main",
        ],
    },
)
