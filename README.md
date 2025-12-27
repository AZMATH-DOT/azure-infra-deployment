# AI Infrastructure Architecture

This project contains the complete infrastructure code for an end-to-end AI system on Azure.

## Project Structure
- `infrastructure/`: Azure Machine Learning workspace resources.
- `src/`: Model serving code (Flask + Docker).
- `kubernetes/`: AKS deployment manifests.
- `monitoring/`: Grafana & Prometheus configuration.
- `pipelines/`: Azure DevOps & AML pipelines.
- `config/`: Operational policies (Security, Cost, Backup).

## Usage

### 1. Prerequisites
- Azure Subscription
- Azure CLI
- Docker
- Python 3.8+
- Kubernetes CLI (kubectl)

### 2. Local Development
To run the model serving locally:

1.  **Install dependencies**:
    ```bash
    pip install -r src/requirements.txt
    ```

2.  **Generate Dummy Model** (for testing):
    ```bash
    python scripts/create_dummy_model.py
    ```

3.  **Run the Scoring Service**:
    ```bash
    python src/score.py
    ```
    The service will start at `http://localhost:5001`.
    - **Health Check**: `http://localhost:5001/health`
    - **Prediction**: POST to `http://localhost:5001/score`

### 3. Deployment
Refer to `pipelines/azure-pipelines.yml` for the CI/CD flow.

1.  **Infrastructure**: Deploy AML workspace using `infrastructure/aml-workspace-setup.yml`.
2.  **Pipeline**: Commit changes to trigger the Azure DevOps pipeline.

## GitHub Setup
To push this project to GitHub:

1.  Create a new repository on GitHub.
2.  Run the following commands:
    ```bash
    git remote add origin https://github.com/<YOUR-USERNAME>/<YOUR-REPO-NAME>.git
    git branch -M main
    git push -u origin main
    ```
