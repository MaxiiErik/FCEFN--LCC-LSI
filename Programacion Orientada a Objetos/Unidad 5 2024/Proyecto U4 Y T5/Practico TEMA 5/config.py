"""# Clave secreta utilizada por Flask para mantener la seguridad de la sesión y otros procesos de seguridad.
SECRET_KEY = "GDtfDCFYjD"

# URI de la base de datos. Aquí se configura SQLite como el sistema de gestión de base de datos y 
# se especifica que el archivo de base de datos se llamará 'datos.sqlite3'.
SQLALCHEMY_DATABASE_URI = 'sqlite:///datos.sqlite3'

# Deshabilita el seguimiento de modificaciones en SQLAlchemy para ahorrar recursos. 
# Esta opción, si se habilita, consume memoria adicional y no es necesaria para la mayoría de las aplicaciones.
SQLALCHEMY_TRACK_MODIFICATIONS = False"""

import os

# Clave secreta utilizada por Flask para mantener la seguridad de la sesión y otros procesos de seguridad.
SECRET_KEY = "GDtfDCFYjD"

# Obtiene la ruta absoluta del directorio actual (donde se encuentra tu aplicación).
basedir = os.path.abspath(os.path.dirname(__file__))

# Construye la URI de la base de datos utilizando la ruta dinámica.
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'datos.sqlite3')

# Deshabilita el seguimiento de modificaciones en SQLAlchemy para ahorrar recursos.
SQLALCHEMY_TRACK_MODIFICATIONS = False

