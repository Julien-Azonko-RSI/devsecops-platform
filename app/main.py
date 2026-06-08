import os
import redis
import psycopg2
from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

# Connexion Redis
cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    password=os.getenv("REDIS_PASSWORD", ""),
    decode_responses=True
)

# Connexion PostgreSQL
def get_db():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "postgres"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )

# Endpoint 1 : vérifier que l'app fonctionne
@app.route("/health")
def health():
    return jsonify({"status": "ok"})

# Endpoint 2 : tester Redis
@app.route("/cache")
def test_cache():
    cache.set("message", "Bonjour depuis Redis !")
    valeur = cache.get("message")
    return jsonify({"cache": valeur})

# Endpoint 3 : tester PostgreSQL
@app.route("/users")
def get_users():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, nom FROM utilisateurs;")
    users = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify({"users": users})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
