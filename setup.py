from setuptools import setup, find_packages

setup(
    name="zlambov-antigravity-skills",
    version="1.2.2",
    description="Agent Governance Framework Skills for Google Antigravity",
    author="ZlamboV",
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "global_skills": ["**/*", "*"],
        "project_templates": ["**/*", "*"],
    },
    install_requires=[
        "click>=8.0.0"
    ],
    entry_points={
        "console_scripts": [
            "zlambov-skills=zlambov_skills.cli:main",
        ],
    },
)
