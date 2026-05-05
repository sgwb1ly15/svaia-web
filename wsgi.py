import sys
import os

# Apunta al directorio raíz de esta app
path = '/home/sgwb1ly15/svaia/web'
if path not in sys.path:
    sys.path.insert(0, path)

from app import app as application
