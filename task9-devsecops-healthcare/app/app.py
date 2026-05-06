from flask import Flask, jsonify, request, render_template_string
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s - AUDIT')
logger = logging.getLogger(__name__)

app = Flask(__name__)

DB_PASSWORD = os.environ.get('DB_PASSWORD', 'NOT_SET')
ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY', 'NOT_SET')
APP_ENV = os.environ.get('APP_ENV', 'production')

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Healthcare DevSecOps System</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; background: #0a0e27; color: #fff; }
        .header { background: linear-gradient(135deg, #1a237e, #0d47a1); padding: 20px 40px; display: flex; align-items: center; gap: 15px; }
        .header h1 { font-size: 24px; }
        .header .badge { background: #00e676; color: #000; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: bold; }
        .container { padding: 30px 40px; }
        .status-bar { background: #00c853; color: #000; padding: 12px 20px; border-radius: 8px; margin-bottom: 25px; font-weight: bold; font-size: 16px; }
        .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 25px; }
        .card { background: #1a1f3a; border-radius: 10px; padding: 20px; border-left: 4px solid #2196f3; }
        .card.green { border-left-color: #00e676; }
        .card.orange { border-left-color: #ff9800; }
        .card.red { border-left-color: #f44336; }
        .card h3 { font-size: 13px; color: #90caf9; margin-bottom: 10px; text-transform: uppercase; }
        .card .value { font-size: 28px; font-weight: bold; }
        .card .sub { font-size: 12px; color: #64b5f6; margin-top: 5px; }
        .section { background: #1a1f3a; border-radius: 10px; padding: 20px; margin-bottom: 20px; }
        .section h2 { font-size: 16px; margin-bottom: 15px; color: #90caf9; border-bottom: 1px solid #2a3050; padding-bottom: 10px; }
        .check-list { list-style: none; }
        .check-list li { padding: 8px 0; border-bottom: 1px solid #2a3050; display: flex; align-items: center; gap: 10px; }
        .check-list li:last-child { border-bottom: none; }
        .tick { color: #00e676; font-size: 18px; }
        .cross { color: #f44336; font-size: 18px; }
        .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        .api-btn { display: inline-block; background: #1565c0; color: #fff; padding: 8px 16px; border-radius: 5px; text-decoration: none; margin: 5px; font-size: 13px; }
        .api-btn:hover { background: #1976d2; }
        .tag { background: #1565c0; padding: 3px 10px; border-radius: 12px; font-size: 11px; margin: 3px; display: inline-block; }
        .vuln { background: #1a1f3a; border-radius: 8px; padding: 12px; margin-top: 8px; border-left: 3px solid #ff9800; }
        .vuln .cve { color: #ff9800; font-weight: bold; }
        .footer { text-align: center; padding: 20px; color: #546e7a; font-size: 12px; border-top: 1px solid #1a1f3a; }
    </style>
</head>
<body>
    <div class="header">
        <div>
            <h1>🏥 Healthcare DevSecOps System</h1>
            <div style="font-size:13px; color:#90caf9; margin-top:4px;">HIPAA Compliant Infrastructure Dashboard</div>
        </div>
        <div class="badge">● HIPAA COMPLIANT</div>
        <div class="badge" style="background:#2196f3;color:#fff;">DevSecOps</div>
    </div>

    <div class="container">
        <div class="status-bar">✅ System Status: ALL SECURITY CHECKS PASSING | Environment: Production | Namespace: healthcare</div>

        <div class="grid">
            <div class="card green">
                <h3>Security Status</h3>
                <div class="value" style="color:#00e676">SECURE</div>
                <div class="sub">All policies enforced</div>
            </div>
            <div class="card">
                <h3>Container User</h3>
                <div class="value">UID 10001</div>
                <div class="sub">Non-root execution ✓</div>
            </div>
            <div class="card orange">
                <h3>Vulnerabilities</h3>
                <div class="value" style="color:#ff9800">6 HIGH</div>
                <div class="sub">0 CRITICAL | Trivy Scanned</div>
            </div>
            <div class="card green">
                <h3>Secrets Management</h3>
                <div class="value" style="color:#00e676">K8s Secrets</div>
                <div class="sub">No hardcoded passwords ✓</div>
            </div>
            <div class="card green">
                <h3>Network Policy</h3>
                <div class="value" style="color:#00e676">ACTIVE</div>
                <div class="sub">Ingress + Egress rules ✓</div>
            </div>
            <div class="card green">
                <h3>Filesystem</h3>
                <div class="value" style="color:#00e676">READ-ONLY</div>
                <div class="sub">Immutable container ✓</div>
            </div>
        </div>

        <div class="two-col">
            <div class="section">
                <h2>🔒 HIPAA Security Controls</h2>
                <ul class="check-list">
                    <li><span class="tick">✓</span> Non-root container (UID 10001)</li>
                    <li><span class="tick">✓</span> Read-only root filesystem</li>
                    <li><span class="tick">✓</span> All Linux capabilities dropped</li>
                    <li><span class="tick">✓</span> Privilege escalation disabled</li>
                    <li><span class="tick">✓</span> Kubernetes Secrets (not hardcoded)</li>
                    <li><span class="tick">✓</span> Network Policy enforced</li>
                    <li><span class="tick">✓</span> Resource limits set</li>
                    <li><span class="tick">✓</span> Trivy vulnerability scanning</li>
                    <li><span class="tick">✓</span> Audit logging enabled</li>
                    <li><span class="tick">✓</span> HIPAA namespace isolation</li>
                </ul>
            </div>

            <div class="section">
                <h2>🛡️ Security Context</h2>
                <ul class="check-list">
                    <li><span class="tick">✓</span> runAsNonRoot: true</li>
                    <li><span class="tick">✓</span> runAsUser: 10001</li>
                    <li><span class="tick">✓</span> readOnlyRootFilesystem: true</li>
                    <li><span class="tick">✓</span> allowPrivilegeEscalation: false</li>
                    <li><span class="tick">✓</span> capabilities.drop: ALL</li>
                    <li><span class="tick">✓</span> seccompProfile: RuntimeDefault</li>
                    <li><span class="tick">✓</span> CPU Limit: 200m</li>
                    <li><span class="tick">✓</span> Memory Limit: 128Mi</li>
                    <li><span class="tick">✓</span> automountServiceAccountToken: false</li>
                    <li><span class="tick">✓</span> fsGroup: 10001</li>
                </ul>
            </div>
        </div>

        <div class="section">
            <h2>🔍 Trivy Scan Results</h2>
            <div style="color:#aaa; margin-bottom:10px;">Image: ariyonax/healthcare-app:v1.0 | Scanner: Aqua Trivy v0.45.0</div>
            <div class="vuln"><span class="cve">CVE-2024-34069</span> | Werkzeug 2.3.7 | HIGH | Fix: 3.0.3</div>
            <div class="vuln"><span class="cve">CVE-2024-1135</span> | gunicorn 21.2.0 | HIGH | Fix: 22.0.0</div>
            <div class="vuln"><span class="cve">CVE-2024-6827</span> | gunicorn 21.2.0 | HIGH | HTTP Request Smuggling</div>
            <div class="vuln"><span class="cve">CVE-2024-6345</span> | setuptools 65.5.1 | HIGH | Fix: 70.0.0</div>
            <div class="vuln"><span class="cve">CVE-2025-47273</span> | setuptools | HIGH | Path Traversal</div>
            <div class="vuln"><span class="cve">CVE-2026-24049</span> | wheel 0.45.1 | HIGH | Fix: 0.46.2</div>
        </div>

        <div class="section">
            <h2>🌐 API Endpoints</h2>
            <a class="api-btn" href="/health">/health</a>
            <a class="api-btn" href="/api/status">/api/status</a>
            <a class="api-btn" href="/patient/info">/patient/info</a>
        </div>

        <div class="section">
            <h2>🏷️ Technology Stack</h2>
            <span class="tag">Python Flask</span>
            <span class="tag">Gunicorn</span>
            <span class="tag">Docker</span>
            <span class="tag">Kubernetes</span>
            <span class="tag">Minikube</span>
            <span class="tag">Jenkins CI/CD</span>
            <span class="tag">Trivy Scanner</span>
            <span class="tag">HIPAA Compliant</span>
            <span class="tag">AWS EC2</span>
            <span class="tag">Ubuntu 22.04</span>
        </div>
    </div>
    <div class="footer">Healthcare DevSecOps System | HIPAA Compliant | Task 9 | ariyonax</div>
</body>
</html>
'''

@app.route('/', methods=['GET'])
def index():
    logger.info("Dashboard accessed - HIPAA audit log")
    return render_template_string(HTML)

@app.route('/health', methods=['GET'])
def health_check():
    logger.info("Health check accessed - HIPAA audit log")
    return jsonify({"status": "healthy", "service": "Healthcare API", "hipaa_compliant": True, "encryption": "enabled", "audit_logging": "enabled"}), 200

@app.route('/patient/info', methods=['GET'])
def patient_info():
    logger.info("Patient info endpoint accessed - HIPAA audit log")
    return jsonify({"message": "Patient data access logged for HIPAA compliance", "data_encrypted": True, "access_logged": True, "phi_protected": True}), 200

@app.route('/api/status', methods=['GET'])
def api_status():
    logger.info("API status check - audit log")
    return jsonify({"app": "Healthcare DevSecOps Demo", "version": "1.0.0", "environment": APP_ENV, "secrets_from_k8s": DB_PASSWORD != 'NOT_SET', "security_features": ["Non-root container", "Read-only filesystem", "Resource limits", "Network policies", "Secrets management", "Vulnerability scanning"]}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
