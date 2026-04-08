
from setuptools import setup, find_packages


setup(
    name="RTICapture",
    version="0.1.0",
    description="RTI image capture helper",
    author="caspar.lucas",
    packages=find_packages(),
    install_requires=[
        "gphoto2",
        "wxPython",
    ],
    entry_points={
    'console_scripts': [
        
    ],
    'gui_scripts': [
        'rticapture = RTICapture.App.gui:main',
    ],
},
)
