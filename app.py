import numpy as np
import pandas as pd
from flask import Flask, request, jsonify, render_template, redirect, flash, send_file
from sklearn.preprocessing import MinMaxScaler
from werkzeug.utils import secure_filename
import pickle

import numpy as np
import pandas as pd
from flask import Flask, request, jsonify, render_template, redirect, flash, send_file
from sklearn.preprocessing import MinMaxScaler
from werkzeug.utils import secure_filename
import pickle
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC

app = Flask(__name__) #Initialize the flask App

fraud = pickle.load(open('fraud.pkl','rb'))
@app.route('/')
@app.route('/first')
def first():
    return render_template('first.html')



#@app.route('/future')
#def future():
#	return render_template('future.html')    

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "admin":
            return redirect('/upload')

        else:
            return render_template('login.html')

    return render_template('login.html')
@app.route('/upload')
def upload():
    return render_template('upload.html')  
@app.route('/preview', methods=['POST'])
def preview():
    if request.method == "POST":
        dataset = request.files['datasetfile']
        df = pd.read_csv(dataset, encoding='unicode_escape')
        df.set_index('Id', inplace=True)

        total_transactions = len(df)
        fraud_transactions = len(df[df['fraud'] == 1])
        genuine_transactions = len(df[df['fraud'] == 0])
        fraud_percentage = round((fraud_transactions / total_transactions) * 100, 2)

        return render_template(
            "preview.html",
            df_view=df,
            total_transactions=total_transactions,
            fraud_transactions=fraud_transactions,
            genuine_transactions=genuine_transactions,
            fraud_percentage=fraud_percentage
        )


#@app.route('/home')
#def home():
 #   return render_template('home.html')

@app.route('/prediction', methods = ['GET', 'POST'])
def prediction():
    return render_template('prediction.html')


#@app.route('/upload')
#def upload_file():
#   return render_template('BatchPredict.html')



@app.route('/predict',methods=['POST'])
def predict():
	int_feature = [x for x in request.form.values()]
	 
	final_features = [np.array(int_feature)]
	 
	result=fraud.predict(final_features)
	if result == 1:
			result = "Transaction Fraudulent"
	else:
		result = "Genuine Transaction"
	
	return render_template('prediction.html', prediction_text= result)
    
@app.route('/performance')
def performance():
	return render_template('performance.html')
    
@app.route('/chart')
def chart():
	return render_template('chart.html')   
    
    
    
if __name__ == "__main__":
    app.run(debug=True)
