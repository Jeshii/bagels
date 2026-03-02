from app import init_db, create_app

if __name__ == '__main__':
    init_db(force=True)
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5001)
