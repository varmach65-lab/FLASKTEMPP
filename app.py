from flask import Flask,render_template
app = Flask(__name__)

@app.route('/')     #http://127.0.0.1:5000/
def Home():
    return render_template('Home.html')

@app.route('/about')     #http://127.0.0.1:5000/about
def About():
    return render_template('About.html')

@app.route('/contact') 
def Contact():
    return render_template('Contact.html')

@app.route('/greet', methods=['GET','POST'])
def Greet():
    name="vera raju varma"
    return render_template('Greet.html', data=name)



if __name__ == '__main__':
    app.run(debug=True)