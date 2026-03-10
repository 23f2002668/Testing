# web_app.py - Main Flask application for AgentForce CRM
from flask import Flask, render_template, jsonify, request, render_template_string
from app import AgentForceCRM
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Initialize AgentForce CRM
crm = AgentForceCRM()

# HTML Template for the main page
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AgentForce CRM - AI-Powered Salesforce Automation</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        /* Header Styles */
        .header {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }
        
        .header h1 {
            font-size: 2.5em;
            color: #333;
            margin-bottom: 10px;
        }
        
        .header h1 span {
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .badge-container {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            margin: 20px 0;
        }
        
        .badge {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 8px 16px;
            border-radius: 50px;
            font-size: 0.9em;
            font-weight: 500;
        }
        
        /* Metrics Grid */
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 25px;
            margin-bottom: 30px;
        }
        
        .metric-card {
            background: white;
            border-radius: 20px;
            padding: 25px;
            text-align: center;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-5px);
        }
        
        .metric-icon {
            font-size: 2.5em;
            margin-bottom: 15px;
        }
        
        .metric-value {
            font-size: 2.8em;
            font-weight: bold;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1.2;
        }
        
        .metric-label {
            color: #666;
            font-size: 1.1em;
            margin-top: 10px;
        }
        
        /* Agent Cards */
        .agents-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
            margin-bottom: 30px;
        }
        
        .agent-card {
            background: white;
            border-radius: 20px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        
        .agent-card.planner { border-top: 5px solid #4299e1; }
        .agent-card.retriever { border-top: 5px solid #48bb78; }
        .agent-card.executor { border-top: 5px solid #ed8936; }
        
        .agent-title {
            font-size: 1.5em;
            font-weight: 600;
            margin-bottom: 5px;
        }
        
        .agent-model {
            color: #666;
            font-size: 0.9em;
            margin-bottom: 15px;
            padding-bottom: 15px;
            border-bottom: 1px solid #e2e8f0;
        }
        
        .agent-tasks {
            list-style: none;
        }
        
        .agent-tasks li {
            padding: 8px 0;
            color: #4a5568;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .agent-tasks li:before {
            content: "✓";
            color: #48bb78;
            font-weight: bold;
        }
        
        /* Opportunity Section */
        .opportunity-section {
            background: white;
            border-radius: 20px;
            padding: 25px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        
        .section-title {
            font-size: 1.5em;
            color: #333;
            margin-bottom: 20px;
        }
        
        .opportunity-selector {
            display: flex;
            gap: 15px;
            margin-bottom: 25px;
        }
        
        .opportunity-selector select {
            flex: 1;
            padding: 12px;
            border: 2px solid #e2e8f0;
            border-radius: 10px;
            font-size: 1em;
            background: white;
            cursor: pointer;
        }
        
        .btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 10px;
            font-size: 1em;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s ease;
        }
        
        .btn:hover {
            transform: scale(1.05);
        }
        
        .btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }
        
        /* Result Section */
        .result-section {
            background: #1a202c;
            border-radius: 10px;
            padding: 20px;
            margin-top: 20px;
        }
        
        .result-section pre {
            color: #a0aec0;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            overflow-x: auto;
            white-space: pre-wrap;
            word-wrap: break-word;
        }
        
        /* Salesforce Connection Status */
        .connection-status {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 15px;
            background: #f7fafc;
            border-radius: 10px;
            margin: 20px 0;
        }
        
        .status-dot {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: #48bb78;
        }
        
        .status-dot.connected { background: #48bb78; }
        .status-dot.disconnected { background: #f56565; }
        
        /* Loading Spinner */
        .spinner {
            border: 3px solid #f3f3f3;
            border-top: 3px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 20px auto;
            display: none;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        /* Responsive Design */
        @media (max-width: 768px) {
            .agents-grid {
                grid-template-columns: 1fr;
            }
            
            .opportunity-selector {
                flex-direction: column;
            }
            
            .metric-value {
                font-size: 2em;
            }
        }
        
        /* Footer */
        .footer {
            text-align: center;
            color: white;
            margin-top: 40px;
            padding: 20px;
        }
        
        .footer a {
            color: white;
            text-decoration: none;
            opacity: 0.9;
        }
        
        .footer a:hover {
            opacity: 1;
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>🤖 <span>AgentForce CRM</span></h1>
            <p>Three-Agent AI System for Automated Salesforce Data Completion</p>
            <div class="badge-container">
                <span class="badge">Microsoft AI Unlocked 2026</span>
                <span class="badge">Track 4: Agent Teamwork</span>
                <span class="badge">Team MOON-Lab</span>
            </div>
            
            <!-- Salesforce Connection Status -->
            <div class="connection-status" id="connectionStatus">
                <div class="status-dot" id="statusDot"></div>
                <span id="statusText">Checking Salesforce connection...</span>
            </div>
        </div>
        
        <!-- Metrics Grid -->
        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-icon">⏱️</div>
                <div class="metric-value" id="timeSaved">45</div>
                <div class="metric-label">Minutes Saved</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon">🎯</div>
                <div class="metric-value" id="confidence">88%</div>
                <div class="metric-label">Avg Confidence</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon">📊</div>
                <div class="metric-value" id="fieldsUpdated">3</div>
                <div class="metric-label">Fields Updated</div>
            </div>
            <div class="metric-card">
                <div class="metric-icon">🔄</div>
                <div class="metric-value" id="similarDeals">10</div>
                <div class="metric-label">Similar Deals</div>
            </div>
        </div>
        
        <!-- Agents Section -->
        <div class="agents-grid">
            <div class="agent-card planner">
                <div class="agent-title">🧠 Planner</div>
                <div class="agent-model">Phi-4-reasoning (14B)</div>
                <ul class="agent-tasks">
                    <li>Detect missing fields</li>
                    <li>Create strategy</li>
                    <li>Plan tool calls</li>
                </ul>
            </div>
            
            <div class="agent-card retriever">
                <div class="agent-title">🔍 Retriever</div>
                <div class="agent-model">Phi-4-mini-instruct (3.8B)</div>
                <ul class="agent-tasks">
                    <li>Fetch account history</li>
                    <li>Find similar deals</li>
                    <li>Analyze context</li>
                </ul>
            </div>
            
            <div class="agent-card executor">
                <div class="agent-title">⚡ Executor</div>
                <div class="agent-model">Phi-4-mini-instruct (3.8B)</div>
                <ul class="agent-tasks">
                    <li>Update Salesforce records</li>
                    <li>Add audit logs</li>
                    <li>Calculate time saved</li>
                </ul>
            </div>
        </div>
        
        <!-- Opportunity Processing -->
        <div class="opportunity-section">
            <h2 class="section-title">📋 Process Opportunity</h2>
            <div class="opportunity-selector">
                <select id="opportunitySelect">
                    <option value="OPP-001">OPP-001: Acme Corp - Q1 Deal (Missing: Stage, Date, Amount)</option>
                    <option value="OPP-002">OPP-002: TechCorp - Enterprise License (Complete)</option>
                    <option value="OPP-003">OPP-003: HealthInc - Implementation (Missing: Stage, Date)</option>
                </select>
                <button class="btn" onclick="processOpportunity()" id="processBtn">Process</button>
            </div>
            
            <div class="spinner" id="spinner"></div>
            
            <div class="result-section" id="result">
                <pre>Ready to process an opportunity...</pre>
            </div>
        </div>
        
        <!-- Footer -->
        <div class="footer">
            <p>Created by <strong>Shahzada Moon</strong> | Team MOON-Lab | IIT Madras</p>
            <p><a href="https://github.com/23f2002668" target="_blank">GitHub</a> • <a href="https://23f2002668.github.io/Portfolio" target="_blank">Portfolio</a> • 23f2002668@ds.study.iitm.ac.in</p>
        </div>
    </div>
    
    <script>
        // Check connection status on load
        window.onload = function() {
            checkConnection();
        };
        
        function checkConnection() {
            fetch('/api/connection-status')
                .then(response => response.json())
                .then(data => {
                    const dot = document.getElementById('statusDot');
                    const text = document.getElementById('statusText');
                    
                    if (data.connected) {
                        dot.className = 'status-dot connected';
                        text.textContent = '✅ Connected to Salesforce • ' + data.records + ' records available';
                    } else {
                        dot.className = 'status-dot disconnected';
                        text.textContent = '⚠️ Using mock data • ' + data.message;
                    }
                });
        }
        
        function processOpportunity() {
            const select = document.getElementById('opportunitySelect');
            const oppId = select.value;
            const btn = document.getElementById('processBtn');
            const spinner = document.getElementById('spinner');
            const result = document.getElementById('result');
            
            btn.disabled = true;
            spinner.style.display = 'block';
            result.innerHTML = '<pre>Processing... 🤔</pre>';
            
            fetch('/api/process', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ opportunity_id: oppId })
            })
            .then(response => response.json())
            .then(data => {
                // Update metrics
                if (data.executor) {
                    document.getElementById('timeSaved').textContent = data.executor.time_saved?.minutes_saved || 0;
                    document.getElementById('confidence').textContent = (data.executor.avg_confidence || 0) + '%';
                    document.getElementById('fieldsUpdated').textContent = data.executor.fields_updated || 0;
                    document.getElementById('similarDeals').textContent = data.retriever?.similar_deals_count || 0;
                }
                
                // Display result
                result.innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
            })
            .catch(error => {
                result.innerHTML = '<pre>Error: ' + error + '</pre>';
            })
            .finally(() => {
                btn.disabled = false;
                spinner.style.display = 'none';
            });
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/connection-status')
def connection_status():
    """Check Salesforce connection status"""
    try:
        # Try to query Salesforce
        if hasattr(crm, 'sf') and crm.sf and not crm.sf.mock_mode:
            result = crm.sf.query("SELECT COUNT() FROM Opportunity")
            count = result.get('totalSize', 0)
            return jsonify({
                'connected': True,
                'records': count,
                'message': f'Connected to Salesforce with {count} records'
            })
        else:
            return jsonify({
                'connected': False,
                'records': 0,
                'message': 'Running in mock mode (Salesforce connection optional)'
            })
    except:
        return jsonify({
            'connected': False,
            'records': 0,
            'message': 'Running in mock mode (demo ready)'
        })

@app.route('/api/process', methods=['POST'])
def process():
    """Process an opportunity"""
    data = request.json
    opp_id = data.get('opportunity_id', 'OPP-001')
    
    try:
        result = crm.process_opportunity(opp_id)
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Error processing opportunity'
        }), 500

@app.route('/api/metrics')
def metrics():
    """Get current metrics"""
    return jsonify({
        'time_saved': 45,
        'confidence': 88,
        'fields_updated': 3,
        'similar_deals': 10
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)