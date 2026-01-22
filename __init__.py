from trytond.pool import Pool
from .student import Student

def register():
    Pool.register(
        Student,
        module='student', type_='model')
from . import routes
