import re
from pathlib import Path

from setuptools import setup


def read_version():
    # ad_api/version.py is the single source of the version: it is what
    # reaches the User-Agent and the docs. Read it as text instead of
    # importing the package, whose dependencies may not be installed yet
    # when setuptools builds.
    text = Path('ad_api/version.py').read_text(encoding='utf-8')
    match = re.search(r'__version__\s*=\s*"([^"]+)"', text)
    if match is None:
        raise RuntimeError('no __version__ found in ad_api/version.py')
    return match.group(1)

setup(
    name='python-amazon-ad-api',
    version=read_version(),
    python_requires='>=3.9',
    install_requires=[
        "requests>=2.27.1,<2.35.0",
        "six>=1.16,<1.18",
        "cachetools>=5.0,<8.1",
        "pycryptodome>=3.13,<4.9",
        "pytz>=2021.3,<2027.0",
        "confuse>=1.7,<2.4",
    ],
    packages=[
        'ad_api',
        'ad_api.api',
        'ad_api.auth',
        'ad_api.base',
        'ad_api.shared',
        'ad_api.api.sp',
        'ad_api.api.sb',
        'ad_api.api.sd',
        'ad_api.api.st',
        'ad_api.api.v1',
        'ad_api.api.amc',
        'ad_api.api.dsp',
    ],
    url='https://github.com/denisneuf/python-amazon-ad-api',
    license='MIT',
    author='Daniel Alvaro',
    author_email='denisneuf@hotmail.com',
    description='Python wrapper for the Amazon Advertising API',
)
