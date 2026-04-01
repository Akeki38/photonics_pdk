from setuptools import setup, find_packages

setup(
    name='photonics_pdk_project',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='A project for characterizing and simulating a Silicon Nitride Photonic Design Kit (PDK).',
    packages=find_packages(include=['pypdk', 'pypdk.*']),
    install_requires=[
        'gdsfactory',
        'tidy3d',
        'matplotlib',
        'numpy',
        'seaborn',
        'holoviews',
        'bokeh',
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)