from flask import Flask, render_template,  request
from entidades.sorteo import Sorteo

app = Flask(__name__)


#request -> petición
#response -> respuesta
#client -> cliente

@app.route('/')
@app.route('/index')
def adivimar_proceso():
   return render_template ('index.html', resultado=None)

@app.route('/sorteo', methods= ['POST'])
def sorteo():
    try:
        premio_total = int(request.form.get('premio_total'))
        num1 = int(request.form.get('value1'))
        num2 = int(request.form.get('value2'))
        num3 = int(request.form.get('value3'))

        sorteo = Sorteo(premio_total=premio_total, value1=num1, value2=num2, value3=num3)
        resultado = sorteo.adivinar_proceso()
        return render_template('index.html', resultado = resultado)
    except (ValueError):
        return render_template('index.html', resultado = "Error: Ingrese un número válido")

if __name__ == "__main__":
    app.run(debug=True)