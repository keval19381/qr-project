from app import app

# This file is needed for Vercel serverless deployment
# It exposes the Flask application as "app"

if __name__ == '__main__':
    app.run(debug=True) 