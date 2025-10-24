from flask import Flask, request

app = Flask(__name__)

@app.route('', methods=['GET', 'POST'])
def greet()
    if request.method == 'POST'
        name = request.form.get('name', 'Guest')
        age = request.form.get('age', 'unknown')
        return f
        h2Hello, {name}!h2
        pYou are {age} years old.p
        a href=Go backa
        
    return '''
    h2Enter your detailsh2
    form method=POST
        Name input type=text name=namebrbr
        Age input type=number name=agebrbr
        input type=submit value=Greet Me
    form
    '''

if __name__ == '__main__'
    app.run(debug=True)