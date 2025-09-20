from __future__ import unicode_literals

from setuptools import setup, find_packages


setup(
    name='indico_messaging',
    version='0.0.1',
    packages=find_packages(),
    platforms='any',
    install_requires=[
        'indico>=3.0.0'
    ],
    entry_points={
        'indico.plugins': {'messaging = indico_messaging.plugin:MessagingPlugin'}
    }
)
