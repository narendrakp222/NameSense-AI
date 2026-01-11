from flask import Flask,render_template,request
import requests 


app=Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result',methods=['post'])
def about():
    name=request.form.get("nameofgender")
    response=requests.get(" https://api.genderize.io?name="+name)
    response1=response.json()

    name_of=response1['name']
    gender=response1['gender']
    probability=response1['probability']


    
    return render_template('result.html',name=name_of,gender=gender,probability=probability)




app.run(debug=True)