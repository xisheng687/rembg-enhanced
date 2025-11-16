#!/usr/bin/env python3
"""
Setup script for rembg-enhanced

Install: pip install -e .
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="rembg-enhanced",
    version="1.0.0",
    author="Anonymous Non-Programmer with Claude AI",
    author_email="",
    description="Enhancement layer for rembg - solves white object and ring-shaped object challenges",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/xisheng687/rembg-enhanced",
    packages=find_packages(),
    py_modules=["rembg_enhanced"],
    python_requires=">=3.8",
    install_requires=[
        "rembg>=2.0.50",
        "Pillow>=10.0.0",
        "opencv-python>=4.8.0",
        "numpy>=1.24.0",
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Multimedia :: Graphics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    keywords="background-removal rembg image-processing computer-vision white-object ring-detection",
    project_urls={
        "Bug Reports": "https://github.com/xisheng687/rembg-enhanced/issues",
        "Source": "https://github.com/xisheng687/rembg-enhanced",
        "Original rembg": "https://github.com/danielgatis/rembg",
    },
)
