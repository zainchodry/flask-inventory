from app import create_app  # Import factory function

app = create_app()  # Create Flask app instance

if __name__ == "__main__":
    app.run(debug=True)  # Run the app in debug mode
