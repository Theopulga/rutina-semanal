from flask import Flask


app = Flask(__name__)



@app.route('/saludo/<nombre>')
def saludo_nombre(nombre):
    """
    Esta función de vista se activa cuando alguien visita la ruta '/saludo/<nombre>'.
    Muestra un mensaje de bienvenida personalizado con el nombre proporcionado.
    """
    return f'Hola {nombre} bienvenido a mi app flask'


if __name__ == '__main__':

    app.run(debug=True)