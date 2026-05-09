from setuptools import find_packages, setup
from typing import List

HYPHEN_E_DOT = '-e .'

def install_packages(file_path:str) -> List[str]:
    """
    this function takes the requirements.txt file path traverses through each line and return a list with each line as a 
    string element
    """
    requirements = [] # Initialize an empty list
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n","") for req in requirements]
        
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)

    return requirements

setup (
name='mlproject',
version='0.0.1',
author='Anurag',
author_email='anur.gupta2016@gmail.com',
packages=find_packages(),
install_requires=install_packages('requirements.txt')
)