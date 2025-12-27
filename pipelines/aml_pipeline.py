from azureml.core import Workspace, Experiment, Environment
from azureml.core.compute import AksCompute, ComputeTarget
from azureml.core.conda_dependencies import CondaDependencies
from azureml.core.model import Model, InferenceConfig
from azureml.core.webservice import AksWebservice
from azureml.core.compute_target import ComputeTargetException
from azureml.pipeline.core import Pipeline, PipelineData
from azureml.pipeline.steps import PythonScriptStep
from azureml.core.runconfig import RunConfiguration

# Initialize workspace
ws = Workspace.from_config()

# Create or get AKS cluster
try:
    aks_target = AksCompute(ws, 'aks-cluster')
    print('Found existing AKS cluster')
except ComputeTargetException:
    prov_config = AksCompute.provisioning_configuration(
        agent_count=3,
        vm_size='Standard_D3_v2',
        location='eastus2'
    )
    aks_target = ComputeTarget.create(
        workspace=ws,
        name='aks-cluster',
        provisioning_configuration=prov_config
    )
    aks_target.wait_for_completion(show_output=True)

# Create environment with Docker
env = Environment(name='ml-docker-env')
env.docker.enabled = True
env.docker.base_image = 'mcr.microsoft.com/azureml/base:intelmpi2018.3-ubuntu18.04'
env.python.conda_dependencies = CondaDependencies.create(
    pip_packages=[
        'scikit-learn==0.24.2',
        'pandas==1.2.4',
        'numpy==1.19.5',
        'azureml-sdk',
        'joblib'
    ]
)

# Create inference config
inference_config = InferenceConfig(
    entry_script='score.py',
    environment=env,
    source_directory='./src'
)

# Configure AKS deployment
aks_config = AksWebservice.deploy_configuration(
    cpu_cores=1,
    memory_gb=2,
    autoscale_enabled=True,
    autoscale_min_replicas=3,
    autoscale_max_replicas=10,
    autoscale_target_utilization=70,
    auth_enabled=True,
    enable_app_insights=True,
    collector_port=None
)

# Deploy model
model = Model(ws, name='best-model', version=1)
service = Model.deploy(
    workspace=ws,
    name='ml-model-service',
    models=[model],
    inference_config=inference_config,
    deployment_config=aks_config,
    deployment_target=aks_target,
    overwrite=True
)

service.wait_for_deployment(show_output=True)
