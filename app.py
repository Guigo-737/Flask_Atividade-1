from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html', title='Home')


@app.route('/page1')
def page1():
    return render_template('page1.html', title='Página 1')


@app.route('/page2')
def page2():
    return render_template('page2.html', title='Página 2')


if __name__ == '__main__':
    app.run(debug=True)
