from setuptools import find_packages, setup
from typing import List


def get_requirements() -> List[str]:
    """
    This function returns a list of requirements from requirements.txt.
    """
    requirement_list: List[str] = []

    try:
        with open("requirements.txt", "r") as file:
            lines = file.readlines()

            for line in lines:
                requirement = line.strip()

                # Ignore empty lines, comments, and local package installation
                if (
                    requirement
                    and not requirement.startswith("#")
                    and requirement != "-e ."
                ):
                    requirement_list.append(requirement)

    except FileNotFoundError:
        raise FileNotFoundError(
            "requirements.txt file not found. Please create it."
        )

    return requirement_list


setup(
    name="medical_chatbot",
    version="0.0.1",
    author="Anil Kumar",
    author_email="aneeldoera@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements(),
)
