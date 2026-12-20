from setuptools import setup, find_packages


setup(
    name='database_lib',
    version='1.0.0',
    description='KCSpotifyAnalyzer\'s SQLAlchemy database',
    url='https://github.com/Zancmok/KCSpotifyAnalyzer',
    author='Zancmok',
    packages=find_packages(),
    install_requires=[
        'pymysql',
        'sqlalchemy'
    ]
)
