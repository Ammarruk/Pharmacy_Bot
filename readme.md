
# 🧑‍⚕️ Apollo Pharmacy Chatbot

**Apollo Pharmacy Chatbot** is an intelligent AI assistant designed to help customers quickly find information about pharmacy products, services, and FAQs. Built using **Flask** and **Groq API**, it delivers an interactive and user-friendly experience for web users.

---

## 🚀 Key Features

* **Smart Conversational AI:** Provides accurate and real-time responses to customer queries.
* **Web-Based Interface:** Clean and responsive frontend built with **HTML, CSS, and JavaScript**.
* **Client-Specific Configuration:** Easily adaptable for different pharmacy clients via `client.json`.
* **Secure API Integration:** API keys and sensitive data managed safely using `.env` files.
* **Well-Organized Project Structure:** Easy to navigate and maintain for developers.

---

## 📂 Project Structure

```
Apollo-Pharmacy-Chatbot/
│
├── app.py                # Main Flask application
├── client.json           # Client-specific settings
├── chat.ipynb            # Notebook for testing AI interactions
├── requirements.txt      # Project dependencies
├── .env                  # Environment variables (API keys, configurations)
│
├── templates/
│   └── index.html        # Main HTML frontend
│
└── static/
    ├── css/
    │   └── style.css     # Styling for web interface
    └── js/
        └── script.js     # JavaScript for chatbot interactions
```

---

## 📝 How It Works

The chatbot uses **Groq AI** to process and respond to user queries. Customers can ask about:

* Pharmacy products
* Health services
* General FAQs

Responses are generated in real-time and can be customized through `client.json` to reflect specific client requirements.

---

## 💡 Notes

* Ensure the API key in `.env` is valid to enable AI responses.
* Frontend static files (`CSS/JS`) are linked in `index.html` for a smooth user experience.
* `chat.ipynb` can be used for testing or fine-tuning AI queries before deployment.

---

## 📈 Future Improvements

* Voice-enabled interaction for hands-free usage.
* Multi-language support for broader customer reach.
* Enhanced context-awareness for more natural conversations.

---

## 🛠️ Technologies Used

* **Backend:** Python, Flask
* **AI:** Groq API
* **Frontend:** HTML, CSS, JavaScript
* **Utilities:** Jupyter Notebook for testing, `.env` for secure configuration
