# Proyecto Cinepolis - Entrega de Código

Este documento contiene el código de la ruta (Flask), el formulario y la estructura HTML solicitada.

---

## 1. Código de la Ruta (Backend - app.py)
Este archivo maneja la lógica de negocio, incluyendo validaciones de cantidad de boletas y aplicación de descuentos.

```python
from flask import Flask, render_template, request

app = Flask(__name__)

TICKET_PRICE = 12000

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        try:
            name = request.form.get('name')
            num_buyers = int(request.form.get('num_buyers', 0))
            num_tickets = int(request.form.get('num_tickets', 0))
            has_cineco = request.form.get('has_cineco') == 'si'

            # Regla: Máximo 7 boletas por persona
            if num_tickets > 7 * num_buyers:
                error = f"No es posible comprar más de 7 boletas por persona. El máximo para {num_buyers} compradores es {7 * num_buyers}."
            else:
                total_initial = num_tickets * TICKET_PRICE
                
                # Descuento por cantidad
                discount1 = 0
                if num_tickets > 5:
                    discount1 = 0.15
                elif num_tickets >= 3:
                    discount1 = 0.10
                
                amount_after_discount1 = total_initial * (1 - discount1)
                
                # Descuento adicional Tarjeta CINECO (10%)
                if has_cineco:
                    final_amount = amount_after_discount1 * 0.90
                else:
                    final_amount = amount_after_discount1
                
                result = {
                    'name': name,
                    'num_buyers': num_buyers,
                    'num_tickets': num_tickets,
                    'total': f"${final_amount:,.0f}"
                }
        except ValueError:
            error = "Por favor ingrese valores válidos en todos los campos."

    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)
```

---

## 2. Formulario y HTML (Frontend - templates/index.html)
Se utiliza **Flowbite** y **Tailwind CSS** para una interfaz moderna y responsiva.

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cinepolis - Venta de Boletas</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/flowbite/2.3.0/flowbite.min.css" rel="stylesheet" />
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
        body {
            font-family: 'Outfit', sans-serif;
            background-color: #002b5c;
        }
    </style>
</head>
<body class="min-h-screen flex items-center justify-center p-4">
    <div class="max-w-4xl w-full bg-white rounded-3xl shadow-2xl overflow-hidden">
        <!-- Encabezado -->
        <div class="bg-gradient-to-r from-blue-900 to-blue-700 p-8 flex flex-col items-center text-white">
            <h1 class="text-4xl font-bold mb-2">Cinépolis</h1>
            <p class="text-blue-100 italic">LA CAPITAL DEL CINE</p>
        </div>

        <div class="p-8">
            <form method="POST" class="grid grid-cols-1 md:grid-cols-2 gap-8">
                <!-- Sección de Entradas -->
                <div class="space-y-6">
                    <h2 class="text-2xl font-semibold border-b pb-2">Entradas</h2>
                    <div>
                        <label class="block mb-2 text-sm font-medium">Nombre</label>
                        <input type="text" name="name" class="bg-gray-50 border border-gray-300 rounded-xl block w-full p-2.5" required>
                    </div>
                    <div>
                        <label class="block mb-2 text-sm font-medium">Cantidad Compradores</label>
                        <input type="number" name="num_buyers" min="1" class="bg-gray-50 border border-gray-300 rounded-xl block w-full p-2.5" required>
                    </div>
                    <div>
                        <span class="block mb-2 text-sm font-medium">Tarjeta CINECO</span>
                        <div class="flex gap-4">
                            <label><input type="radio" value="si" name="has_cineco"> Si</label>
                            <label><input type="radio" value="no" name="has_cineco" checked> No</label>
                        </div>
                    </div>
                    <div>
                        <label class="block mb-2 text-sm font-medium">Cantidad De Boletas</label>
                        <input type="number" name="num_tickets" min="1" class="bg-gray-50 border border-gray-300 rounded-xl block w-full p-2.5" required>
                    </div>
                </div>

                <!-- Sección de Salidas -->
                <div class="space-y-6">
                    <h2 class="text-2xl font-semibold border-b pb-2">Salidas</h2>
                    <div class="bg-gray-50 rounded-2xl p-6 border text-center">
                        <span class="text-sm text-gray-500">Valor a Pagar</span>
                        <div class="text-4xl font-bold text-blue-700">
                            {{ "{{ result.total if result else '$0' }}" }}
                        </div>
                    </div>
                    {% if error %}
                    <div class="p-4 text-sm text-red-800 rounded-xl bg-red-50">
                        {{ "{{ error }}" }}
                    </div>
                    {% endif %}
                </div>

                <!-- Botones -->
                <div class="col-span-full flex gap-4">
                    <button type="submit" class="flex-1 bg-blue-700 text-white rounded-xl py-3.5">Procesar</button>
                    <button type="reset" class="px-5 py-3.5 border rounded-xl">Limpiar</button>
                </div>
            </form>
        </div>
    </div>
</body>
</html>
```
