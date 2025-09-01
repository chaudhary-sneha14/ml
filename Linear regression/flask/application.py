from flask import Flask,request,jsonify,render_template
import pickle
from sklearn.preprocessing import StandardScaler
import numpy as np
import pandas as pd

application=Flask(__name__)
app=application

#import ridge regressor and standard scalar pickle
ridge_model=pickle.load(open('../model/ridge.pkl','rb'))
standard_scale=pickle.load(open('../model/scaler.pkl','rb'))

@app.route("/")
def index():
    return render_template('index.html')

@app.route('/predict_datapoint',methods=['GET','POST'])
def predict_datapoint():
    if request.method=='POST':      
    # collect inputs from form
      temp = float(request.form["Temperature"])
      rh = float(request.form["RH"])
      ws = float(request.form["Ws"])
      rain = float(request.form["Rain"])
      ffmc = float(request.form["FFMC"])
      dmc = float(request.form["DMC"])
      isi = float(request.form["ISI"])
      classes = float(request.form.get("Classes"))
      region = float(request.form.get("Region"))

      new_data_scaled=standard_scale.transform([[temp, rh, ws, rain, ffmc, dmc, isi,classes, region]]
)
      result=ridge_model.predict(new_data_scaled)

      return render_template('home.html',results=result[0])

    else:
        return render_template('home.html')

if __name__=="__main__":
    app.run(host="0.0.0.0")