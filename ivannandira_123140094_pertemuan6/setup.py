"""Konfigurasi packaging untuk aplikasi Pyramid pyramid_mahasiswa."""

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
    'pyramid',
    'pyramid_jinja2',
    'pyramid_debugtoolbar',
    'pyramid_retry',
    'pyramid_tm',
    'SQLAlchemy>=2.0,<3.0',
    'transaction',
    'zope.sqlalchemy',
    'waitress',
    'alembic',
    'psycopg2-binary',
]

tests_require = [
    'WebTest',
    'pytest',
]

setup(
    name='pyramid_mahasiswa',
    version='1.0.0',
    description='Aplikasi RESTful API Manajemen Mahasiswa dan Matakuliah dengan Pyramid',
    long_description=README,
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Pyramid',
        'Topic :: Internet :: WWW/HTTP',
        'Topic :: Internet :: WWW/HTTP :: WSGI :: Application',
    ],
    author='Ivan Nandira Mangunang',
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    extras_require={
        'testing': tests_require,
    },
    install_requires=requires,
    entry_points={
        'paste.app_factory': [
            'main = pyramid_mahasiswa:main',
        ],
        'console_scripts': [
            'initialize_pyramid_mahasiswa_db=pyramid_mahasiswa.scripts.initialize_db:main',
        ],
    },
)
