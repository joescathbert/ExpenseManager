from flask import Flask

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mi_clave_secreta_2025_lab'

import pages
import api

if __name__ == '__main__':
    app.run()