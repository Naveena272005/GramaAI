from gtts import gTTS
import os
from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template("index.html")

# Air Page
@app.route('/air')
def air():
    return render_template("air.html")

# Water Page
@app.route('/water')
def water():
    return render_template("water.html")

# Symptom Page
@app.route('/symptom')
def symptom():
    return render_template("symptom.html")

# Air Result
@app.route('/air_result', methods=['POST'])
def air_result():
    aqi = random.randint(50, 200)

    if aqi < 100:
        message = "Air quality is Good. Safe for outdoor work."
        tamil_text = "காற்றின் தரம் நல்லதாக உள்ளது. வெளியே வேலை செய்யலாம்."
        color = "green"
        status = "GOOD"
    elif aqi < 150:
        message = "Air quality is Moderate. Elderly avoid long exposure."
        tamil_text = "காற்றின் தரம் மிதமானது. முதியவர்கள் வெளியே நீண்ட நேரம் இருக்க வேண்டாம்."
        color = "orange"
        status = "MODERATE"
    else:
        message = "Air quality is Poor. Avoid outdoor work."
        tamil_text = "காற்றின் தரம் மோசமாக உள்ளது. வெளியே வேலை செய்ய வேண்டாம்."
        color = "red"
        status = "POOR"

    # Generate Tamil voice
    tts = gTTS(tamil_text, lang='ta')
    tts.save("static/voice.mp3")

    return render_template("result.html",
                           title="Air Quality Result",
                           result=message,
                           value=aqi,
                           color=color,
                           status=status)


# Water Result
# Water Result
@app.route('/water_result', methods=['POST'])
def water_result():
    source = request.form['source']

    if source == "borewell":
        message = "Water is generally safe. Boil before drinking."
        tamil_text = "தண்ணீர் பொதுவாக பாதுகாப்பானது. குடிக்கும் முன் கொதிக்கவிடவும்."
        color = "green"
        status = "SAFE"
    elif source == "river":
        message = "Water contamination risk high. Please filter and boil."
        tamil_text = "தண்ணீர் மாசுபட்டிருக்கலாம். வடிகட்டி கொதிக்கவைத்து குடிக்கவும்."
        color = "orange"
        status = "MODERATE RISK"
    else:
        message = "Water quality uncertain. Use purification before drinking."
        tamil_text = "தண்ணீரின் தரம் உறுதி இல்லை. சுத்திகரித்து குடிக்கவும்."
        color = "red"
        status = "HIGH RISK"

    # Generate Tamil voice
    tts = gTTS(tamil_text, lang='ta')
    tts.save("static/voice.mp3")

    return render_template("result.html",
                           title="Water Safety Result",
                           result=message,
                           value=source,
                           color=color,
                           status=status)



# Symptom Result
# Symptom Result
@app.route('/symptom_result', methods=['POST'])
def symptom_result():
    symptom = request.form['symptom']

    if symptom == "fever":
        message = "Possible infection. Drink fluids and visit PHC if it continues."
        tamil_text = "தொற்று இருக்கலாம். அதிக தண்ணீர் குடிக்கவும். நீடித்தால் மருத்துவமனை செல்லவும்."
        color = "orange"
        status = "CAUTION"
    elif symptom == "cough":
        message = "Possible cold. Avoid dust and stay hydrated."
        tamil_text = "சளி இருக்கலாம். தூசியை தவிர்க்கவும். அதிக தண்ணீர் குடிக்கவும்."
        color = "green"
        status = "MILD"
    else:
        message = "Possible water-related issue. Use safe drinking water."
        tamil_text = "தண்ணீர் காரணமாக இருக்கலாம். பாதுகாப்பான தண்ணீர் பயன்படுத்தவும்."
        color = "red"
        status = "RISK"

    # Generate Tamil voice
    tts = gTTS(tamil_text, lang='ta')
    tts.save("static/voice.mp3")

    return render_template("result.html",
                           title="Health Suggestion",
                           result=message,
                           value=symptom,
                           color=color,
                           status=status)



if __name__ == "__main__":
    app.run(debug=True)


    
