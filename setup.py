#!/usr/bin/env python3
"""
Setup script for the Data Visualization Book project.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="data-visualization-book",
    version="1.0.0",
    author="Data Visualization Team",
    author_email="contact@dataviz-book.com",
    description="A comprehensive book on data visualization from fundamentals to advanced practices",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/data-visualization-book",
    project_urls={
        "Bug Reports": "https://github.com/your-username/data-visualization-book/issues",
        "Source": "https://github.com/your-username/data-visualization-book",
        "Documentation": "https://github.com/your-username/data-visualization-book#readme",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Visualization",
        "Topic :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=6.0.0",
            "black>=21.0.0",
            "flake8>=3.9.0",
            "sphinx>=4.0.0",
            "sphinx-rtd-theme>=0.5.0",
        ],
        "jupyter": [
            "jupyter>=1.0.0",
            "ipywidgets>=7.6.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "dataviz-book=dataviz_book.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
