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

            if num_tickets > 7 * num_buyers:
                error = f"No es posible comprar más de 7 boletas por persona. El máximo para {num_buyers} compradores es {7 * num_buyers}."
            else:
                total_initial = num_tickets * TICKET_PRICE
                
                # Apply initial discount based on quantity
                discount1 = 0
                if num_tickets > 5:
                    discount1 = 0.15
                elif num_tickets >= 3:
                    discount1 = 0.10
                
                amount_after_discount1 = total_initial * (1 - discount1)
                
                # Apply CINECO discount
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
