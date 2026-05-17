from setuptools import setup, find_packages

setup(
    name="socialpost-generator",
    version="1.0.0",
    description="Convert long-form content to social media posts in one command",
    author="Content Tools",
    py_modules=["socialpost"],
    entry_points={
        "console_scripts": [
            "socialpost=socialpost:main",
        ],
    },
    python_requires=">=3.8",
)
