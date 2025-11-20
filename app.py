import json
import torch
import nltk
import pickle
import random
import os
from datetime import datetime
import numpy as np
import pandas as pd
pd.set_option('mode.chained_assignment', None)  # Suppress SettingWithCopyWarning

from nnet import NeuralNet
from nltk_utils import bag_of_words
from flask import Flask, render_template, url_for, request, jsonify

# Download NLTK data if not already downloaded
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

random.seed(datetime.now().timestamp())

device = torch.device('cpu')
FILE = "models/data.pth"

# Load model with error handling
try:
    model_data = torch.load(FILE, map_location=device)
    input_size = model_data['input_size']
    hidden_size = model_data['hidden_size']
    output_size = model_data['output_size']
    all_words = model_data['all_words']
    tags = model_data['tags']
    model_state = model_data['model_state']

    nlp_model = NeuralNet(input_size, hidden_size, output_size).to(device)
    nlp_model.load_state_dict(model_state)
    nlp_model.eval()
except Exception as e:
    print(f"Error loading model: {e}")
    raise

# Load datasets with error handling
try:
    diseases_description = pd.read_csv("data/symptom_Description.csv")
    diseases_description['Disease'] = diseases_description['Disease'].apply(lambda x: x.lower().strip(" "))

    disease_precaution = pd.read_csv("data/symptom_precaution.csv")
    disease_precaution['Disease'] = disease_precaution['Disease'].apply(lambda x: x.lower().strip(" "))

    symptom_severity = pd.read_csv("data/Symptom-severity.csv")
    symptom_severity = symptom_severity.applymap(lambda s: s.lower().strip(" ").replace(" ", "") if type(s) == str else s)
except Exception as e:
    print(f"Error loading datasets: {e}")
    raise

# Load pickled files
try:
    with open('data/list_of_symptoms.pickle', 'rb') as data_file:
        symptoms_list = pickle.load(data_file)

    with open('models/fitted_model.pickle2', 'rb') as modelFile:
        prediction_model = pickle.load(modelFile)
except Exception as e:
    print(f"Error loading pickled files: {e}")
    raise

user_symptoms = set()

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False  # Support non-ASCII characters

def get_symptom(sentence):
    sentence = nltk.word_tokenize(sentence)
    X = bag_of_words(sentence, all_words)
    X = X.reshape(1, X.shape[0])
    X = torch.from_numpy(X)

    output = nlp_model(X)
    _, predicted = torch.max(output, dim=1)
    tag = tags[predicted.item()]

    probs = torch.softmax(output, dim=1)
    prob = probs[0][predicted.item()]
    prob = prob.item()

    return tag, prob

@app.route('/')
def index():
    data = []
    user_symptoms.clear()
    try:
        with open("static/assets/files/ds_symptoms.txt", "r", encoding='utf-8') as file:
            all_symptoms = file.readlines()
            for s in all_symptoms:
                data.append(s.replace("'", "").replace("_", " ").replace(",\n", ""))
        data = json.dumps(data)
    except Exception as e:
        print(f"Error loading symptoms file: {e}")
        data = json.dumps([])

    return render_template('index.html', data=data)


@app.route('/symptom', methods=['GET', 'POST'])
def predict_symptom():
    try:
        if not request.json or 'sentence' not in request.json:
            return jsonify("Please provide a valid sentence."), 400
        
        sentence = request.json['sentence']
        
        if sentence.replace(".", "").replace("!","").lower().strip() == "done":
            if not user_symptoms:
                response_sentence = random.choice(
                    ["I can't know what disease you may have if you don't enter any symptoms :)",
                    "Meddy can't know the disease if there are no symptoms...",
                    "You first have to enter some symptoms!"])
            else:
                try:
                    x_test = []
                    
                    for each in symptoms_list: 
                        if each in user_symptoms:
                            x_test.append(1)
                        else: 
                            x_test.append(0)

                    x_test = np.asarray(x_test)            
                    disease = prediction_model.predict(x_test.reshape(1,-1))[0]
                    
                    # Get disease description
                    disease_lower = disease.strip(" ").lower()
                    description_data = diseases_description.loc[diseases_description['Disease'] == disease_lower, 'Description']
                    if not description_data.empty:
                        description = description_data.iloc[0]
                    else:
                        description = "Description not available. Please consult a healthcare professional for more information."
                    
                    # Get precautions
                    precaution = disease_precaution[disease_precaution['Disease'] == disease_lower]
                    if not precaution.empty:
                        prec_list = []
                        for col in ['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']:
                            if col in precaution.columns and pd.notna(precaution[col].iloc[0]):
                                prec_list.append(str(precaution[col].iloc[0]))
                        if prec_list:
                            precautions = 'Precautions: ' + ", ".join(prec_list)
                        else:
                            precautions = "Precautions: Please consult a healthcare professional."
                    else:
                        precautions = "Precautions: Please consult a healthcare professional."
                    
                    response_sentence = f"It looks to me like you have <b>{disease}</b>. <br><br> <i>Description: {description}</i>" + f"<br><br><b>{precautions}</b>"
                    
                    # Calculate severity
                    severity = []
                    for each in user_symptoms: 
                        symptom_lower = each.lower().strip(" ").replace(" ", "")
                        severity_data = symptom_severity.loc[symptom_severity['Symptom'] == symptom_lower, 'weight']
                        if not severity_data.empty:
                            severity.append(severity_data.iloc[0])
                    
                    if severity and (np.mean(severity) > 4 or np.max(severity) > 5):
                        response_sentence = response_sentence + "<br><br><span style='color: #d32f2f;'><b>⚠️ Important:</b> Considering your symptoms are severe, and Meddy isn't a real doctor, you should consider talking to one immediately.</span>"

                    user_symptoms.clear()
                    severity.clear()
                except Exception as e:
                    print(f"Error in prediction: {e}")
                    response_sentence = "I'm sorry, there was an error processing your symptoms. Please try again."
                    user_symptoms.clear()
        else:
            try:
                symptom, prob = get_symptom(sentence)
                if prob > .5:
                    response_sentence = f"Hmm, I'm <b>{(prob * 100):.2f}%</b> sure this is <b>{symptom.replace('_', ' ')}</b>."
                    user_symptoms.add(symptom)
                else:
                    response_sentence = "I'm sorry, but I don't understand that symptom. Could you try rephrasing it?"
            except Exception as e:
                print(f"Error processing symptom: {e}")
                response_sentence = "I'm sorry, there was an error processing your message. Please try again."

        return jsonify(response_sentence.replace("_", " "))
    except Exception as e:
        print(f"Error in predict_symptom: {e}")
        return jsonify("An error occurred. Please try again."), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
