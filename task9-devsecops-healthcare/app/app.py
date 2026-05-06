from flask import Flask, jsonify, request
import os
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s - AUDIT'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

DB_PASSWORD = os.environ.get('DB_PASSWORD', 'NOT_SET')
ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY', 'NOT_SET')
APP_ENV = os.environ.get('APP_ENV', 'production')

@app.route('/health', methods=['GET'])
def health_check():
    logger.info("Health check accessed - HIPAA audit log")
    return jsonify({
        "status": "healthy",
        "service": "Healthcare API",
        "hipaa_compliant": True,
        "encryption": "enabled",
        "audit_logging": "enabled"
    }), 200

@app.route('/patient/info', methods=['GET'])
def patient_info():
    logger.info("Patient info endpoint accessed - HIPAA audit log")
    return jsonify({
        "message": "Patient data access logged for HIPAA compliance",
        "data_encrypted": True,
        "access_logged": True,
        "phi_protected": True
    }), 200

@app.route('/api/status', methods=['GET'])
def api_status():
    logger.info("API status check - audit log")
    return jsonify({
        "app": "Healthcare DevSecOps Demo",
        "version": "1.0.0",
        "environment": APP_ENV,
        "secrets_from_k8s": DB_PASSWORD != 'NOT_SET',
        "security_features": [
            "Non-root container",
            "Read-only filesystem",
            "Resource limits",
            "Network policies",
            "Secrets management",
            "Vulnerability scanning"
        ]
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
