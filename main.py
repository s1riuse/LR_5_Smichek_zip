from flask import Flask, render_template

app = Flask(__name__) # в этой строке создается объект приложения

@app.route('/') # декоратор, который связывает представление с URL
def hello_world(): # функция представления
    return render_template("index.html")

app.run("0.0.0.0")  # запуск приложения