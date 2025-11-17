from flask import Flask, render_template, redirect, request

app = Flask(__name__)

@app.route("/")
def index():
    variavel = "Bem-vindo ao Google Fake!"
    return render_template("index.html", mensagem=variavel)

@app.route("/images")
def images():
    return render_template("images.html")

@app.route("/advanced")
def advanced():
    return render_template("advanced.html")

# exemplo de rota que usa redirect():
@app.route("/buscar")
def buscar():
    q = request.args.get("q")
    return redirect(f"https://www.google.com/search?q={q}")

if __name__ == "__main__":
    app.run(debug=True)