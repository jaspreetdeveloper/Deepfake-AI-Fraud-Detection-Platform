"""
app.py - Flask Application Entry Point
Deepfake & AI Fraud Detection Platform
"""
import os
import sys
import json
import math

# Ensure backend directory is in path
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, jsonify, send_from_directory, send_file
from flask.json.provider import DefaultJSONProvider
from flask_cors import CORS
from config import Config
from utils.db import init_db
from utils.numpy_encoder import NumpyEncoder
from routes.auth import auth_bp
from routes.upload import upload_bp
from routes.analyze import analyze_bp
from routes.results import results_bp
from routes.history import history_bp


# ── Global numpy-safe JSON provider ──────────────────────────────────────────
class NumpyJSONProvider(DefaultJSONProvider):
    """Flask JSON provider that handles numpy types globally."""
    def dumps(self, obj, **kwargs):
        return json.dumps(obj, cls=NumpyEncoder, **kwargs)

    def loads(self, s, **kwargs):
        return json.loads(s, **kwargs)


# Frontend directory (one level up from backend/)
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), '..', 'frontend')


def create_app():
    """Application factory pattern."""
    app = Flask(__name__, static_folder=None)
    app.json_provider_class = NumpyJSONProvider
    app.json = NumpyJSONProvider(app)
    app.config.from_object(Config)

    # ── CORS ──────────────────────────────────────────────────────────────────
    cors_origins = Config.CORS_ORIGINS
    cors_credentials = cors_origins != '*'  # Can't use credentials with wildcard origin
    CORS(app,
         origins=cors_origins,
         supports_credentials=cors_credentials,
         allow_headers=['Content-Type', 'Authorization'],
         methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'])

    # ── Blueprints ────────────────────────────────────────────────────────────
    app.register_blueprint(auth_bp,    url_prefix='/api/auth')
    app.register_blueprint(upload_bp,  url_prefix='/api')
    app.register_blueprint(analyze_bp, url_prefix='/api')
    app.register_blueprint(results_bp, url_prefix='/api')
    app.register_blueprint(history_bp, url_prefix='/api')

    # ── Health check ──────────────────────────────────────────────────────────
    @app.route('/api/health', methods=['GET'])
    def health():
        return jsonify({
            'status': 'online',
            'service': 'DeepGuard AI',
            'version': '1.0.0'
        }), 200

    # ── Reset DB (dev only) — clears all users except admin ──────────────────
    @app.route('/api/reset-db', methods=['GET'])
    def reset_db():
        from utils.db import get_db_connection
        conn = get_db_connection()
        conn.execute("DELETE FROM verification_codes")
        conn.execute("DELETE FROM detection_results")
        conn.execute("DELETE FROM media")
        conn.execute("DELETE FROM users WHERE username != 'admin'")
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Database reset — all accounts cleared except admin'}), 200

    # ── Frontend static file serving ──────────────────────────────────────────
    @app.route('/')
    def index():
        return send_from_directory(FRONTEND_DIR, 'index.html')

    @app.route('/<path:filename>')
    def serve_frontend(filename):
        # Avoid serving API routes as static files
        if filename.startswith('api/'):
            return jsonify({'error': 'Not found'}), 404
        frontend_path = os.path.join(FRONTEND_DIR, filename)
        if os.path.exists(frontend_path) and os.path.isfile(frontend_path):
            return send_from_directory(FRONTEND_DIR, filename)
        # Fallback: serve index.html for SPA-style routing
        return send_from_directory(FRONTEND_DIR, 'index.html')

    # ── Global error handlers ─────────────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'error': 'Endpoint not found'}), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({'error': 'Method not allowed'}), 405

    @app.errorhandler(413)
    def request_entity_too_large(e):
        return jsonify({'error': 'File too large. Maximum allowed size is 50MB.'}), 413

    @app.errorhandler(500)
    def internal_error(e):
        return jsonify({'error': 'Internal server error. Please try again.'}), 500

    return app


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════╗
║        DeepGuard AI - Detection Platform         ║
║        Starting server on port 5000...           ║
╚══════════════════════════════════════════════════╝
    """)

    # Initialize database on first run
    init_db()

    app = create_app()
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=Config.DEBUG,
        use_reloader=True
    )
