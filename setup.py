from setuptools import setup

setup(
    name='trytond_student',
    version='0.0.1',
    description='Student Module',
    packages=['trytond.modules.student'],
    package_dir={'trytond.modules.student': '.'},
    package_data={
        'trytond.modules.student': ['tryton.cfg', '*.xml'],
    },
    entry_points={
        'trytond.modules': [
            'student = trytond.modules.student',
        ],
    },
)
