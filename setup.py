from setuptools import setup, find_packages

setup(
    name="gh-web-cli-tool",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=["keyring", "requests"],
    entry_points={"console_scripts": ["ghwebcli=cli:main"]},
)
