from flask import Flask, request, jsonify, render_template
import google.generativeai as ai

app = Flask(__name__)

# Configure the API
API_KEY = 'AIzaSyDVuJGA2_7N3l7aQI7N0CevkXWYvCKStCk'  # ⚠️ Replace with your valid API key
ai.configure(api_key=API_KEY)

# Create a new model
model = ai.GenerativeModel("gemini-2.5-pro")
chat = model.start_chat()

# List of travel-related keywords
travel_keywords = [
    'travel', 'trip', 'vacation', 'holiday', 'flight', 'hotel', 'booking', 'destination', 'tourist', 'itinerary',
    'journey', 'transport', 'airport', 'visa', 'passport', 'accommodation', 'tour', 'cruise', 'explore',
    "activity", "sightseeing", "attraction", "beach", "mountain", "adventure", "budget",
    "transportation", "weather", "food", "culture", "excursion", "tourism", "backpacking",
    "trip planner", "visit", "places"
]

def is_travel_related(message):
    return any(keyword in message.lower() for keyword in travel_keywords)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat_api():
    message = request.json.get('message')
    try:
        if message.lower() == 'bye':
            response_text = 'Goodbye!'
        elif message.lower() in ['hi', 'hello', 'hii', 'hye']:
            response_text = 'Hello! How can I assist you with your travel plans today?'
        elif message.lower() in ['thank you', 'thanks']:
            response_text = "You're welcome! If you have any more travel questions, feel free to ask."
        elif message.lower() in ['who are you', 'who are you?']:
            response_text = 'I am your travel assistant, here to help you with all your travel-related queries.'
        elif is_travel_related(message):
            if 'recommend a hotel' in message.lower():
                response_text = (
                    "Here are some hotel recommendations:\n"
                    "- Hotel Sunshine\n"
                    "- Grand Palace\n"
                    "- Seaside Resort\n"
                    "Would you like me to suggest based on budget or location?"
                )
            else:
                # Safe Gemini API call
                response = chat.send_message(message)
                response_text = response.text if response else "Sorry, I couldn’t generate a response."
        else:
            response_text = "I'm here to assist with travel-related queries. Could you ask something about travel?"

    except Exception as e:
        # Log error in backend + show message in frontend
        print("Prediction error:", str(e))
        response_text = f"⚠️ Error during prediction: {str(e)}"

    return jsonify({'response': response_text})

if __name__ == '__main__':
    app.run(debug=True)
