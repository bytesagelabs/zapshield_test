"""
Intentionally vulnerable test application — hardcoded secrets, no rate limiting.
Do not deploy or expose to the internet.
"""

from flask import Flask, jsonify, request

app = Flask(__name__)
# Leaked "secret" for session signing (test only)
app.config["SECRET_KEY"] = "flask-test-secret-key-do-not-use-7f3a9c2e1b8d"

# Leaked third-party style credentials (fake values for scanners)
STRIPE_SECRET_KEY = "sk_test_51QxYzAbCdEfGhIjKlMnOpQrStUvWxYz0123456789"
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
SENDGRID_API_KEY = "SG.fake_sendgrid_key_for_testing_only_xxxxxxxxxxxx"


@app.route("/")
def index():
    return jsonify({"service": "flask-test", "status": "ok"})


@app.route("/api/health")
def health():
    return jsonify({"healthy": True})


@app.route("/api/search")
def search():
    """Public endpoint — no rate limiting."""
    q = request.args.get("q", "")
    return jsonify({"query": q, "results": []})


@app.route("/api/webhook", methods=["POST"])
def webhook():
    """Public POST — no auth, no rate limit."""
    return jsonify({"received": True})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
