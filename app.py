from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient(
    "mongodb+srv://keyla_db_user:raissa@cluster0.dhvykea.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
)

db = client.keyla_db


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/movie", methods=["POST"])
def movie_post():
    url_receive = request.form["url_give"]
    star_receive = request.form["star_give"]
    comment_receive = request.form["comment_give"]

    movie_id = url_receive.split("/title/")[1].split("/")[0]

    posters = {
        "tt16311594": {
            "title": "F1 The Movie",
            "image": "static/F1 (2025).jpg"
        },
        "tt1386697": {
            "title": "The Suicide Squad",
            "image": "static/Suicide Squad (2016).jpg"
        },
        "tt0463985": {
            "title": "Fast & Furious: Tokyo Drift",
            "image": "static/The Fast and the Furious_ Tokyo Drift (2006).jpg"
        },
        "tt26350277": {
            "title": "Ballerina",
            "image": "static/Ballerina (2023).jpg"
        }
    }

    movie = posters.get(movie_id, {
        "title": f"IMDb - {movie_id}",
        "image": "static/Default Movie.jpg"
    })

    doc = {
        "image": movie["image"],
        "title": movie["title"],
        "description": url_receive,
        "star": star_receive,
        "comment": comment_receive
    }

    db.movies.insert_one(doc)

    return jsonify({"msg": "POST request!"})


@app.route("/movie", methods=["GET"])
def movie_get():
    movie_list = list(db.movies.find({}, {"_id": False}))
    return jsonify({"movies": movie_list})


if __name__ == "__main__":
    app.run("0.0.0.0", port=5000, debug=True)