"""Konfigurasi packaging untuk aplikasi REST API cafe_api."""

import os

from setuptools import find_packages, setup

here = os.path.abspath(os.path.dirname(__file__))
readme_path = os.path.join(here, 'README.md')
if os.path.exists(readme_path):
    with open(readme_path, encoding='utf-8') as f:
        README = f.read()
else:
    README = ''

requires = [
    'plaster_pastedeploy',
    'pyramid>=2.0.2',
    'pyramid-debugtoolbar>=4.12',
    'pyramid_jinja2',
    'pyramid_retry',
    'pyramid_tm',
    'waitress>=3.0.0',
    'sqlalchemy>=2.0.31,<3.0.0',
    'transaction',
    'zope.sqlalchemy',
    'psycopg2-binary>=2.9.10',
    'alembic>=1.13.0',
    'marshmallow>=3.19.0,<4.0.0',
    'python-dotenv>=1.0.0',
]

tests_require = [
    'pytest>=7.4.0',
    'WebTest>=3.0.0',
]

setup(
    name='cafe_api',
    version='1.0.0',
    description='BrewBase API - RESTful API Category dan MenuItem dengan Pyramid, SQLAlchemy, Alembic, dan Marshmallow',
    long_description=README,
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Pyramid',
        'Topic :: Internet :: WWW/HTTP',
        'Topic :: Internet :: WWW/HTTP :: WSGI :: Application',
    ],
    author='Ivan Nandira Mangunang',
    packages=find_packages(exclude=['tests']),
    include_package_data=True,
    zip_safe=False,
    extras_require={
        'testing': tests_require,
    },
    install_requires=requires,
    entry_points={
        'paste.app_factory': [
            'main = cafe_api:main',
        ],
        'console_scripts': [
            'initialize_cafe_api_db = cafe_api.scripts.initialize_db:main',
        ],
    },
)

