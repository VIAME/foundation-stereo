# Copyright (c) 2025, NVIDIA CORPORATION.  All rights reserved.
#
# NVIDIA CORPORATION and its licensors retain all intellectual property
# and proprietary rights in and to this software, related documentation
# and any modifications thereto.  Any use, reproduction, disclosure or
# distribution of this software and related documentation without an express
# license agreement from NVIDIA CORPORATION is strictly prohibited.

from setuptools import setup, find_packages

setup(
    name="foundation-stereo",
    version="0.1.0",
    description="FoundationStereo: Zero-Shot Stereo Matching",
    author="NVIDIA",
    license="NVIDIA Source Code License",
    packages=find_packages(include=["core", "core.*", "depth_anything", "depth_anything.*"]),
    python_requires=">=3.8",
    install_requires=[],
)
