**AI CHATBOT PLATFORM**

A sophisticated web-based AI chatbot platform built with django and integrated with google's Gemini Flash API.The application provides a seameless interface for users to interact with advanced generative AI,maintaining persistance through localized chat history.

**Key Features**

- **RESTful API Architecure**: Decoupled backend design providing high performance API end points for chat and user services.
- **Generative AI API Integration**:seamlessly connected to Google's Gemini API for state-of-the -art natural language processing.
- **Advanced AI Interaction**: Powered by Google Gemini AI (Flash) for fast and intelligent responses.
- **Secure Authentication System**: Complete user management including registration, login, and secure password reset.
- **Persistent Chat History**: Database-driven message storage allowing users to retrieve past conversations.
- **Modern Web Interface**: Responsive design optimized for professional chat experiences.

## Technology Used ##

- **Backend Framework**: Django 6.0+ (Python)
- **Architecture**: REST API (JSON-based communication)
- **AI Core**: Google Generative AI API (Gemini Pro / Flash)
- **Database**: SQLite3 (Development / Local Storage)
- **Security**: Django Authentication, CSRF Protection, Python-dotenv
- **Frontend**: HTML5, CSS3, JavaScript (with Bootstrap styling)

## Installation & Setup ##

1. **Clone the repository**
2. **Setup Environment Variables**: Create a `.env` file in the root directory and add:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```
5. **Start Server**:
   ```bash
   python manage.py runserver
   ```

## Future Improvement ##
-Real-time streaming responses
-Multi-user chat sessions
-Deployment on cloud platform

