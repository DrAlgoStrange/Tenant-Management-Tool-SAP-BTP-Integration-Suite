# SAP CPI iFlow Management System

A professional web application for managing SAP Cloud Platform Integration (CPI) integration flows (iFlows) with an intuitive interface for starting, stopping, and monitoring integration artifacts across different environments.

## Table of Contents
- [Project Overview](#project-overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Last Updated](#last-updated)

## Project Overview

This application provides a streamlined interface for SAP CPI administrators and developers to manage integration flows across different sectors (Pharma, Med Device) and environments (Dev, PQA, QA, Prod). The system allows users to:

- View all integration flows and their deployment status
- Start stopped integration flows in bulk
- Stop running integration flows in bulk
- Monitor operation results with detailed feedback

## Features

### Core Functionality
- **Tenant Overview**: View all integration flows with their current status
- **Bulk Operations**: Start or stop multiple integration flows simultaneously
- **Real-time Status**: Live status updates for all integration artifacts
- **Error Handling**: Detailed reporting of successful and failed operations

### User Interface
- **Responsive Design**: Professional UI optimized for desktop and mobile
- **Premium Color Scheme**: Eye-soothing colors designed for extended use
- **Loading Indicators**: Clear feedback during backend operations
- **Modal Results**: Detailed operation results in professional modal dialogs

### Security & Environment Management
- **Multi-Environment Support**: Dev, PQA, QA, and Production environments
- **Sector-based Access**: Pharma and Med Device sector segregation
- **Secure Authentication**: OAuth 2.0 integration with SAP CPI

## Prerequisites

Before installing this application, ensure you have the following:

### System Requirements
- Python 3.7 or higher
- Flask 2.0 or higher
- Modern web browser (Chrome, Firefox, Safari, Edge)

### SAP CPI Requirements
- Valid SAP CPI tenant access
- OAuth 2.0 credentials (Client ID, Client Secret)
- Appropriate permissions for integration flow management

### Network Requirements
- Network connectivity to SAP CPI endpoints
- HTTPS access for secure API communications

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/DrAlgoStrange/Tenant-Management-Tool-SAP-BTP-Integration-Suite.git
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install flask requests
```

### 4. Set Up Project Structure
Ensure your project has the following structure:
```
sap-cpi-iflow-management/
├── app.py
├── fetch_data.py
├── deploy_undeploy.py
├── cred.json
├── templates/
│   └── index.html
└── README.md
```

## Configuration

### 1. SAP CPI Credentials
Create a `cred.json` file in the root directory with your SAP CPI credentials:

```json
{
    "base_url": "https://your-tenant.hci.eu1.hana.ondemand.com",
    "token_url": "https://your-tenant.authentication.eu1.hana.ondemand.com",
    "client_id": "your-client-id",
    "client_secret": "your-client-secret",
    "bearer": ""
}
```

### 2. Environment Variables (Optional)
For production deployment, consider using environment variables:
```bash
export SAP_CPI_BASE_URL="https://your-tenant.hci.eu1.hana.ondemand.com"
export SAP_CPI_CLIENT_ID="your-client-id"
export SAP_CPI_CLIENT_SECRET="your-client-secret"
```

## Usage

### Starting the Application
1. Navigate to the project directory
2. Activate your virtual environment
3. Run the Flask application:
```bash
python app.py
```
4. Open your browser and navigate to `http://localhost:5000`

### Using the Web Interface

#### 1. Main Dashboard
- Select your **Sector** (Pharma or Med Device)
- Choose the **Environment** (currently only Dev is enabled)
- Pick an **Action** (Tenant View, Start, or Stop)
- Click **Proceed** to continue

#### 2. Tenant View Mode
- Displays all integration flows with their current status
- Shows package names, iFlow names, and deployment status
- Status indicators: Green (Started), Red (Stopped)
- Use **Back** button to return to main dashboard

#### 3. Start Mode
- Lists all stopped integration flows
- Select desired iFlows using checkboxes
- Click **Execute Selected** to start chosen flows
- View results in modal dialog showing successful and failed operations

#### 4. Stop Mode
- Lists all running integration flows
- Select desired iFlows using checkboxes
- Click **Execute Selected** to stop chosen flows
- View results in modal dialog showing successful and failed operations

### Operation Results
After executing start/stop operations, you'll see:
- **Successfully Processed**: iFlows that were successfully started/stopped
- **Manual Intervention Required**: iFlows that need manual deployment/undeployment

## API Endpoints

### GET /
Returns the main dashboard interface.

### POST /get_iflows
Retrieves integration flow data based on the requested action.

**Request Body:**
```json
{
    "action": "start|stop|tenant view"
}
```

**Response:**
```json
{
    "success": true,
    "iflows": [
        {
            "package": "PackageName",
            "iflow": "iFlowName", 
            "status": "Started|Stopped"
        }
    ],
    "action": "requested_action"
}
```

### POST /execute_action
Executes start/stop operations on selected integration flows.

**Request Body:**
```json
{
    "action": "start|stop",
    "selected_iflows": ["iflow1", "iflow2", "iflow3"]
}
```

**Response:**
```json
{
    "success": true,
    "manual": ["iflow1"],
    "successful": ["iflow2", "iflow3"],
    "action": "start|stop"
}
```

## Project Structure

```
├── app.py                 # Main Flask application
├── fetch_data.py         # SAP CPI data retrieval functions
├── deploy_undeploy.py    # iFlow start/stop operations
├── cred.json            # SAP CPI credentials (not in repo)
├── templates/
│   └── index.html       # Main web interface
└── README.md           # This file
```

### Key Components

#### app.py
Main Flask application containing:
- Route handlers for web interface
- API endpoints for data retrieval and operations
- Error handling and response formatting

#### fetch_data.py
Contains the `tenant_status()` function that:
- Authenticates with SAP CPI using OAuth 2.0
- Retrieves integration package information
- Checks deployment status of integration flows
- Returns structured data about all iFlows

#### deploy_undeploy.py
Contains the `start_stop_iflow()` function that:
- Performs start/stop operations on integration flows
- Handles bulk operations efficiently
- Returns success/failure results for each operation

## Contributing

I welcome contributions to improve this project! Here's how you can help:

### Reporting Issues
- Use the GitHub Issues tab to report bugs
- Include detailed steps to reproduce the issue
- Provide your environment details (Python version, OS, etc.)

### Submitting Changes
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Commit with descriptive messages: `git commit -m "Add feature X"`
5. Push to your fork: `git push origin feature-name`
6. Submit a pull request with detailed description

### Development Guidelines
- Follow PEP 8 Python style guidelines
- Add comments for complex logic
- Test your changes thoroughly
- Update documentation as needed

## Credits

### Contributors
- **Suryanath Tripathy** - Initial development and architecture
- **SAP Community** - API documentation and best practices

### Third-Party Libraries
- **Flask** (BSD-3-Clause License) - Web framework
- **Requests** (Apache 2.0 License) - HTTP library for API calls

### Design Inspiration
- Color scheme inspired by premium enterprise applications
- UI/UX patterns following modern web standards

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### MIT License Summary
- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use
- ❌ Liability
- ❌ Warranty

### Third-Party Licenses
This project uses the following third-party libraries:
- **Flask** (BSD-3-Clause License)
- **Requests** (Apache 2.0 License)


## Screen Shots

- Landing page
<img width="1360" height="644" alt="image" src="https://github.com/user-attachments/assets/5b289b39-6f28-4935-a50d-876c42487a13" />

- Start page
<img width="1359" height="636" alt="image" src="https://github.com/user-attachments/assets/4d2421fc-657e-4111-b20f-7401f06f5dfb" />
<img width="1351" height="633" alt="image" src="https://github.com/user-attachments/assets/e870b905-6d02-4bd6-9343-1410e8a69716" />

- Stop page 
<img width="1338" height="639" alt="image" src="https://github.com/user-attachments/assets/362db203-d82f-4647-80df-472188d0376d" />

- Tenant Overview page
<img width="1345" height="637" alt="image" src="https://github.com/user-attachments/assets/32baeed0-14db-4d36-9e33-3221cf34f344" />


## Support

For support and questions:
- 📧 Email: [your-email@company.com]
- 💬 Issues: [GitHub Issues](https://github.com/yourusername/sap-cpi-iflow-management/issues)
- 📖 Documentation: [Wiki](https://github.com/yourusername/sap-cpi-iflow-management/wiki)

---

**⚠️ Security Note:** Never commit your `cred.json` file to version control. Always use environment variables or secure credential management for production deployments.
