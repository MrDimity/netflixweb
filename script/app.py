from flask import Flask, jsonify
import subprocess

app = Flask(__name__)


@app.route("/generate", methods=["GET"])
def generate():

    try:
        result1 = subprocess.check_output(
            ["python", "script1.py"],
            text=True
        )

        result2 = subprocess.check_output(
            ["python", "script2.py"],
            text=True
        )

        return jsonify({
            "status": "success",
            "result": result1 + "\n" + result2
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e)
        })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )