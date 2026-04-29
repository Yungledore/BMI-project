from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculate():
    bmi = ''
    if request.method == 'POST':
        weight_str = request.form.get('Weight')
        height_str = request.form.get('Height')
        
        if weight_str and height_str:
            weight = float(weight_str)
            height = float(height_str)
            bmi = round(weight / ((height / 100) ** 2), 2)
            
    return render_template("index.html", bmi=bmi)

if __name__ == '__main__':
    app.run(debug=True)