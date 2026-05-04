from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Simple Calculator</h2>
    <form action="/calc">
        <input name="a" type="number" step="any" required>
        <select name="op">
            <option value="+">+</option>
            <option value="-">-</option>
            <option value="*">*</option>
            <option value="/">/</option>
        </select>
        <input name="b" type="number" step="any" required>
        <button type="submit">Calculate</button>
    </form>
    """

@app.route("/calc")
def calc():
    a = float(request.args.get("a"))
    b = float(request.args.get("b"))
    op = request.args.get("op")

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        result = a / b if b != 0 else "Cannot divide by zero"
    else:
        result = "Invalid operation"

    return f"<h3>Result: {result}</h3><a href='/'>Back</a>"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)