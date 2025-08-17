from flask import Flask

app = Flask(__name__)

# Ruta principal
@app.route('/')
def home():
    return 'Hola, Flask está funcionando correctamente 🚀'

# Ruta con parámetro dinámico
@app.route('/usuario/<nombre>')
def usuario(nombre):
    return f'Bienvenido a tu Pagina de Inicio, {nombre}!'

@app.route('/nosotros')
def nosotros():
    return 'Conoce más sobre nosotros.'

@app.route('/productos')
def productos():
    return 'Descubre nuestros productos.'

@app.route('/contacto')
def contacto():
    return 'Contáctanos aquí.'


if __name__ == '__main__':
    app.run(debug=True)
