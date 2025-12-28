from flask import Flask,request,jsonify
import util
app = Flask(__name__)

@app.route('/hello')
def hello():
 util.load_data()
 response = jsonify({'location':util.load_location()})
 response.headers.add("location header","*")
 return response
@app.route('/predict',methods=['POST'])
def predict_home_price ():
 total_sqft = float(request.form['total_sqft'])
 location = request.form['location']
 bhk = int(request.form['bhk'])
 bath = int(request.form['bath'])
 util.load_data()
 response = jsonify({'price':util.predict_price(location,total_sqft,bhk,bath)})
 return response

if __name__ == '__main__':
 print ('flask server')
 app.run()