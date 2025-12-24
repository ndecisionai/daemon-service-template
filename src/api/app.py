from flask import Flask, jsonify

from src.services.tasks import get_last_run, run_job

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/last-run")
def last_run():
    ts = get_last_run()
    return jsonify(last_run=ts)


@app.route("/run-now", methods=["GET"])
def run_now():
    ts = run_job()
    return jsonify(result="ok", timestamp=ts)
