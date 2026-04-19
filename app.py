"""
============================================================
  STOCK ANALYSIS — Flask Web Server
  Mini Project | Design & Analysis of Algorithms
============================================================
  Routes:
    GET  /           → Serve the main HTML page
    POST /analyze    → Run both algorithms, return JSON
    GET  /trace      → Return DP step-by-step trace
============================================================

  Setup:
    pip install flask
    python app.py
    Open: http://localhost:5000
============================================================
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import os, sys

# Make sure we can import from the backend folder
sys.path.insert(0, os.path.dirname(__file__))
from algorithms import solve_dnc, solve_dp, dp_trace

app = Flask(
    __name__,
    static_folder=os.path.join(os.path.dirname(__file__), '..', 'frontend'),
    template_folder=os.path.join(os.path.dirname(__file__), '..', 'frontend')
)

# ─── Default sample dataset ───────────────────────────────
DEFAULT_PRICES = [100, 113, 110, 85, 105, 102, 86, 120]


@app.route('/')
def index():
    """Serve the main HTML page."""
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Accepts a JSON array of stock prices.
    Runs both algorithms and returns results.

    Request body: { "prices": [100, 113, 110, 85, ...] }
    """
    try:
        data   = request.get_json()
        prices = data.get('prices', DEFAULT_PRICES)

        # Validate input
        if not isinstance(prices, list) or len(prices) < 2:
            return jsonify({"error": "Provide at least 2 price values."}), 400

        if not all(isinstance(p, (int, float)) and p >= 0 for p in prices):
            return jsonify({"error": "All prices must be non-negative numbers."}), 400

        # Run both algorithms
        dnc_result = solve_dnc(prices)
        dp_result  = solve_dp(prices)
        trace      = dp_trace(prices)

        return jsonify({
            "prices":  prices,
            "dnc":     dnc_result,
            "dp":      dp_result,
            "trace":   trace,
            "status":  "success"
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/trace', methods=['POST'])
def get_trace():
    """Returns only the DP step-by-step trace (for the table view)."""
    try:
        data   = request.get_json()
        prices = data.get('prices', DEFAULT_PRICES)
        return jsonify({"trace": dp_trace(prices)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    print()
    print("  ╔═══════════════════════════════════════╗")
    print("  ║   Stock Analysis Server Running        ║")
    print("  ║   Open: http://localhost:5000           ║")
    print("  ╚═══════════════════════════════════════╝")
    print()
    app.run(debug=True, port=5000)
