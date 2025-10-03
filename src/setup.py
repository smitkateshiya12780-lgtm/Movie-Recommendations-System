from setuptools import setup

with open("read.md" ,'r' ,encoding='utf-8') as fh :
    long_description = fh.read()

AUTHOR_NAME = ' SMIT KATESHIYA'
SRC_REPO = 'src'
LIST_OF_REQUIREMENT = ['streamlit']

setup(
    name= 'SRC_REPO',
    version='0.0.1',
    author='AUTHOR_NAME',
    author_email='smitkateshiya@gmail.com',
    description="A small project is movie recommend system" ,
    long_description=long_description,
    long_description_content_type='text/markdown',
    package =[SRC_REPO],
    python_requires = '>=3.7',
    install_reqires = LIST_OF_REQUIREMENT ,

)