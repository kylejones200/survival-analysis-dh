#!/usr/bin/env python3
"""
Setup script for Survival Analysis for Digital Humanities
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="survival-analysis-dh",
    version="1.0.0",
    author="Kyle Jones",
    author_email="your-email@example.com",
    description="Survival Analysis Toolkit for Digital Humanities Research",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/survival-analysis-dh",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Topic :: Scientific/Engineering",
        "Topic :: Text Processing",
        "Topic :: Sociology",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    keywords="survival-analysis digital-humanities cultural-analytics genre-analysis",
    project_urls={
        "Bug Reports": "https://github.com/your-username/survival-analysis-dh/issues",
        "Source": "https://github.com/your-username/survival-analysis-dh",
        "Documentation": "https://github.com/your-username/survival-analysis-dh/blob/main/README.md",
    },
)
