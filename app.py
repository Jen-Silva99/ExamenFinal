from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])
        precio_unitario = 9000
        total = cantidad * precio_unitario

        if edad < 18:
            descuento = 0
        elif 18 <= edad <= 30:
            descuento = 0.15
        else:
            descuento = 0.25

        monto_descuento = round(total * descuento)
        total_final = round(total - monto_descuento)

        resultado = {
            'nombre': nombre,
            'total': total,
            'descuento': monto_descuento,
            'total_final': total_final
        }

        return render_template('ejercicio1.html', resultado=resultado)

    return render_template('ejercicio1.html')

@app.route('/resultado1', methods=['POST'])
def resultado1():
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    cantidad = int(request.form['cantidad'])
    precio_unitario = 9000
    total = cantidad * precio_unitario

    if edad < 18:
        descuento = 0
    elif 18 <= edad <= 30:
        descuento = 0.15
    else:
        descuento = 0.25

    monto_descuento = total * descuento
    total_final = total - monto_descuento

    return f"""
    <div style='font-family: Arial; max-width: 500px; margin: 50px auto; background-color: #f9f9f9; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1);'>
        <h2 style='color: #333;'>Resultado del cálculo</h2>
        <p><strong>Nombre del cliente:</strong> {nombre}</p>
        <p><strong>Total sin descuento:</strong> ${total}</p>
        <p><strong>El descuento es:</strong> ${round(monto_descuento)}</p>
        <p><strong>El total a pagar es de:</strong> ${round(total_final)}</p>
    </div>
    """


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        usuario = request.form['usuario']
        clave = request.form['clave']

        if usuario == "juan" and clave == "admin":
            mensaje = f"Bienvenido administrador {usuario}"
        elif usuario == "pepe" and clave == "user":
            mensaje = f"Bienvenido usuario {usuario}"
        else:
            mensaje = "Usuario o contraseña incorrectos"

        return render_template('ejercicio2.html', mensaje=mensaje)

    return render_template('ejercicio2.html')

@app.route('/resultado2', methods=['POST'])
def resultado2():
    usuario = request.form['usuario']
    clave = request.form['clave']

    if usuario == "juan" and clave == "admin":
        mensaje = f"Bienvenido administrador {usuario}"
    elif usuario == "pepe" and clave == "user":
        mensaje = f"Bienvenido usuario {usuario}"
    else:
        mensaje = "Usuario o contraseña incorrectos"

    return f"<h2>{mensaje}</h2>"

if __name__ == '__main__':
    app.run(debug=True)
