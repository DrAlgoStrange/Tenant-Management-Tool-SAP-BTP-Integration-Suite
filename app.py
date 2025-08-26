from flask import Flask, render_template, request, jsonify
import json
import sys
import os

# Import your existing modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from fetch_data import tenant_status
from deploy_undeploy import start_stop_iflow

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_iflows', methods=['POST'])
def get_iflows():
    """Get iFlow data based on action (start/stop/tenant view)"""
    try:
        data = request.get_json()
        action = data.get('action')
        
        # Get tenant status from your function
        tenant_data = tenant_status()
        
        iflows = []
        
        if action == 'start':
            # Get stopped iFlows
            for package_name, package_iflows in tenant_data.items():
                for iflow_name, iflow_data in package_iflows.items():
                    if isinstance(iflow_data, list) and len(iflow_data) > 0:
                        if iflow_data[0] == 'Stopped':
                            iflows.append({
                                'package': package_name,
                                'iflow': iflow_name,
                                'status': 'Stopped'
                            })
        
        elif action == 'stop':
            # Get started iFlows
            for package_name, package_iflows in tenant_data.items():
                for iflow_name, iflow_data in package_iflows.items():
                    if isinstance(iflow_data, list) and len(iflow_data) > 0:
                        if iflow_data[0] == 'Started':
                            iflows.append({
                                'package': package_name,
                                'iflow': iflow_name,
                                'status': 'Started'
                            })
        
        elif action == 'tenant view':
            # Get all iFlows with their status
            for package_name, package_iflows in tenant_data.items():
                for iflow_name, iflow_data in package_iflows.items():
                    if isinstance(iflow_data, list) and len(iflow_data) > 0:
                        iflows.append({
                            'package': package_name,
                            'iflow': iflow_name,
                            'status': iflow_data[0]
                        })
        
        return jsonify({
            'success': True,
            'iflows': iflows,
            'action': action
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/execute_action', methods=['POST'])
def execute_action():
    """Execute start/stop operations on selected iFlows"""
    try:
        data = request.get_json()
        action = data.get('action')
        selected_iflows = data.get('selected_iflows', [])
        
        if not selected_iflows:
            return jsonify({
                'success': False,
                'error': 'No iFlows selected'
            }), 400
        
        # Call your deploy_undeploy function
        operation = 'start' if action == 'start' else 'stop'
        manual_list, success_list = start_stop_iflow(operation, selected_iflows)
        
        return jsonify({
            'success': True,
            'manual': manual_list,
            'successful': success_list,
            'action': action
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True)