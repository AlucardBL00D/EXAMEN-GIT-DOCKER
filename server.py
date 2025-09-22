from flask import Flask, send_file

# Sert index.html à la racine et laisse les fichiers statiques accessibles
# (style.css sera servi directement comme /style.css)
app = Flask(__name__, static_folder='.', static_url_path='')

@app.get("/")
def home():
    return send_file("index.html")

if __name__ == "__main__":
    # L'application doit écouter sur 0.0.0.0:5000
    app.run(host="0.0.0.0", port=5000)
