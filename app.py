from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def inicio():
	return render_template('inicio.html')


@app.route('/colombia')
def colombia():
	return render_template('colombia.html')


@app.route('/brasil')
def brasil():
	return render_template('brasil.html')


@app.route('/argentina')
def argentina():
	return render_template('argentina.html')


if __name__ =='__main__':
	app.run(debug=True)


