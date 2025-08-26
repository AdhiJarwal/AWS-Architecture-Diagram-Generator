#!/usr/bin/env python3
import sys
from diagrams import Diagram, Cluster, Edge
from diagrams.aws.compute import *
from diagrams.aws.database import *
from diagrams.aws.network import *
from diagrams.aws.storage import *
from diagrams.aws.security import *
from diagrams.aws.analytics import *
from diagrams.aws.integration import *
from diagrams.aws.management import *
from diagrams.aws.ml import *
from diagrams.aws.iot import *
from diagrams.aws.blockchain import *
from diagrams.aws.game import *
from diagrams.aws.media import *
from diagrams.aws.mobile import *
from diagrams.aws.devtools import *
from diagrams.aws.business import *
from diagrams.aws.cost import *
from diagrams.aws.migration import *

def generate_architecture(prompt):
    """Generate complete AWS architecture with all possible services"""
    
    filename = "aws_architecture"
    title = "Complete AWS Architecture"
    
    with Diagram(title, show=False, filename=filename, direction="TB", graph_attr={"size": "20,16!", "dpi": "150"}):
        
        services = parse_all_services(prompt)
        
        # External Services (Global/Edge)
        external_services = create_external_services(services)
        
        # Create VPC with comprehensive structure
        with Cluster("VPC (10.0.0.0/16)", graph_attr={"style": "dashed", "color": "blue"}):
            
            # Internet Gateway
            igw = InternetGateway("Internet Gateway")
            
            # Availability Zone A
            with Cluster("Availability Zone A (us-east-1a)", graph_attr={"style": "dotted", "color": "green"}):
                with Cluster("Public Subnet A (10.0.1.0/24)", graph_attr={"style": "solid", "color": "lightblue"}):
                    public_a = create_public_subnet_resources(services, "A")
                
                with Cluster("Private Subnet A (10.0.3.0/24)", graph_attr={"style": "solid", "color": "lightcoral"}):
                    private_a = create_private_subnet_resources(services, "A")
                
                with Cluster("Database Subnet A (10.0.5.0/24)", graph_attr={"style": "solid", "color": "lightyellow"}):
                    db_a = create_database_subnet_resources(services, "A")
            
            # Availability Zone B
            with Cluster("Availability Zone B (us-east-1b)", graph_attr={"style": "dotted", "color": "green"}):
                with Cluster("Public Subnet B (10.0.2.0/24)", graph_attr={"style": "solid", "color": "lightblue"}):
                    public_b = create_public_subnet_resources(services, "B")
                
                with Cluster("Private Subnet B (10.0.4.0/24)", graph_attr={"style": "solid", "color": "lightcoral"}):
                    private_b = create_private_subnet_resources(services, "B")
                
                with Cluster("Database Subnet B (10.0.6.0/24)", graph_attr={"style": "solid", "color": "lightyellow"}):
                    db_b = create_database_subnet_resources(services, "B")
            
            # Shared Services (Multi-AZ)
            shared_services = create_shared_services(services)
            
            # Security & Monitoring
            security_services = create_security_services(services)
            
            # Management & Operations
            mgmt_services = create_management_services(services)
        
        # Create connections
        create_comprehensive_connections(external_services, public_a, public_b, 
                                       private_a, private_b, db_a, db_b, 
                                       shared_services, security_services, mgmt_services)
    
    return f"{filename}.png"

def parse_all_services(prompt):
    """Parse prompt for all possible AWS services"""
    p = prompt.lower()
    
    return {
        # Compute
        'ec2': any(x in p for x in ['ec2', 'server', 'instance', 'compute', 'virtual machine']),
        'lambda': any(x in p for x in ['lambda', 'function', 'serverless']),
        'fargate': any(x in p for x in ['fargate', 'ecs', 'container']),
        'batch': any(x in p for x in ['batch', 'job processing']),
        'lightsail': any(x in p for x in ['lightsail', 'simple']),
        
        # Storage
        's3': any(x in p for x in ['s3', 'storage', 'bucket', 'object']),
        'efs': any(x in p for x in ['efs', 'file system', 'shared storage']),
        'fsx': any(x in p for x in ['fsx', 'lustre', 'windows file']),
        'backup': any(x in p for x in ['backup', 'disaster recovery']),
        
        # Database
        'rds': any(x in p for x in ['rds', 'relational', 'mysql', 'postgres', 'oracle']),
        'dynamodb': any(x in p for x in ['dynamodb', 'nosql', 'document']),
        'redshift': any(x in p for x in ['redshift', 'warehouse', 'analytics']),
        'elasticache': any(x in p for x in ['cache', 'redis', 'memcached']),
        'neptune': any(x in p for x in ['neptune', 'graph', 'neo4j']),
        'timestream': any(x in p for x in ['timestream', 'time series']),
        'documentdb': any(x in p for x in ['documentdb', 'mongodb']),
        
        # Networking
        'vpc': True,  # Always include VPC
        'alb': any(x in p for x in ['load balancer', 'alb', 'elb']),
        'nlb': any(x in p for x in ['network load balancer', 'nlb']),
        'cloudfront': any(x in p for x in ['cloudfront', 'cdn', 'edge']),
        'route53': any(x in p for x in ['route53', 'dns', 'domain']),
        'api_gateway': any(x in p for x in ['api gateway', 'api', 'rest']),
        'direct_connect': any(x in p for x in ['direct connect', 'dedicated']),
        'vpn': any(x in p for x in ['vpn', 'site-to-site']),
        
        # Security
        'iam': any(x in p for x in ['iam', 'identity', 'access', 'role', 'policy']),
        'cognito': any(x in p for x in ['cognito', 'authentication', 'user pool']),
        'waf': any(x in p for x in ['waf', 'firewall', 'protection']),
        'shield': any(x in p for x in ['shield', 'ddos']),
        'secrets': any(x in p for x in ['secrets', 'parameter', 'config']),
        'kms': any(x in p for x in ['kms', 'encryption', 'key']),
        'certificate': any(x in p for x in ['certificate', 'ssl', 'tls']),
        
        # Analytics & ML
        'kinesis': any(x in p for x in ['kinesis', 'stream', 'real-time']),
        'glue': any(x in p for x in ['glue', 'etl', 'data catalog']),
        'athena': any(x in p for x in ['athena', 'query', 'sql']),
        'quicksight': any(x in p for x in ['quicksight', 'dashboard', 'visualization']),
        'sagemaker': any(x in p for x in ['sagemaker', 'machine learning', 'ml', 'ai']),
        'comprehend': any(x in p for x in ['comprehend', 'nlp', 'text analysis']),
        'rekognition': any(x in p for x in ['rekognition', 'image', 'video analysis']),
        'emr': any(x in p for x in ['emr', 'hadoop', 'spark', 'big data']),
        
        # Integration
        'sqs': any(x in p for x in ['sqs', 'queue', 'message']),
        'sns': any(x in p for x in ['sns', 'notification', 'topic']),
        'eventbridge': any(x in p for x in ['eventbridge', 'event', 'bus']),
        'step_functions': any(x in p for x in ['step functions', 'workflow', 'orchestration']),
        'api_gateway': any(x in p for x in ['api gateway', 'api']),
        
        # Management
        'cloudwatch': any(x in p for x in ['cloudwatch', 'monitoring', 'logs', 'metrics']),
        'cloudtrail': any(x in p for x in ['cloudtrail', 'audit', 'logging']),
        'config': any(x in p for x in ['config', 'compliance', 'governance']),
        'systems_manager': any(x in p for x in ['systems manager', 'ssm', 'parameter']),
        'cloudformation': any(x in p for x in ['cloudformation', 'infrastructure as code', 'iac']),
        
        # IoT
        'iot_core': any(x in p for x in ['iot', 'device', 'sensor', 'mqtt']),
        'iot_analytics': any(x in p for x in ['iot analytics', 'device data']),
        'greengrass': any(x in p for x in ['greengrass', 'edge computing']),
        
        # Media
        'media_convert': any(x in p for x in ['media', 'video', 'transcoding']),
        'media_live': any(x in p for x in ['live streaming', 'broadcast']),
        'elastic_transcoder': any(x in p for x in ['transcoder', 'video processing']),
        
        # Mobile
        'amplify': any(x in p for x in ['amplify', 'mobile app', 'web app']),
        'device_farm': any(x in p for x in ['device farm', 'testing']),
        
        # Game
        'gamelift': any(x in p for x in ['gamelift', 'game', 'multiplayer']),
        
        # Blockchain
        'blockchain': any(x in p for x in ['blockchain', 'ledger', 'hyperledger']),
        
        # Business
        'workspaces': any(x in p for x in ['workspaces', 'virtual desktop']),
        'connect': any(x in p for x in ['connect', 'call center', 'contact']),
        'chime': any(x in p for x in ['chime', 'video conference']),
        
        # Developer Tools
        'codecommit': any(x in p for x in ['codecommit', 'git', 'repository']),
        'codebuild': any(x in p for x in ['codebuild', 'build', 'ci']),
        'codedeploy': any(x in p for x in ['codedeploy', 'deployment']),
        'codepipeline': any(x in p for x in ['codepipeline', 'ci/cd', 'pipeline']),
    }

def create_external_services(services):
    """Create services outside VPC"""
    external = []
    
    if services['cloudfront']:
        external.append(CloudFront("CloudFront\nCDN"))
    if services['route53']:
        external.append(Route53("Route 53\nDNS"))
    if services['waf']:
        external.append(WAF("WAF\nFirewall"))
    if services['shield']:
        external.append(Shield("Shield\nDDoS Protection"))
    
    return external

def create_public_subnet_resources(services, az):
    """Create resources in public subnet"""
    resources = []
    
    # NAT Gateway
    resources.append(NATGateway(f"NAT\nGateway {az}"))
    
    # Load Balancers
    if services['alb']:
        resources.append(ALB(f"Application\nLB {az}"))
    if services['nlb']:
        resources.append(NLB(f"Network\nLB {az}"))
    
    # Bastion Host
    if services['ec2']:
        resources.append(EC2(f"Bastion\nHost {az}"))
    
    return resources

def create_private_subnet_resources(services, az):
    """Create resources in private subnet"""
    resources = []
    
    # Compute
    if services['ec2']:
        resources.append(EC2(f"Web\nServer {az}"))
    if services['fargate']:
        resources.append(Fargate(f"Container\nService {az}"))
    if services['lambda']:
        resources.append(Lambda(f"Lambda\nFunction {az}"))
    
    # API Gateway
    if services['api_gateway']:
        resources.append(APIGateway(f"API\nGateway {az}"))
    
    # Cache
    if services['elasticache']:
        resources.append(ElastiCache(f"ElastiCache\n{az}"))
    
    # Queues
    if services['sqs']:
        resources.append(SQS(f"SQS\nQueue {az}"))
    
    # Streaming
    if services['kinesis']:
        resources.append(Kinesis(f"Kinesis\nStream {az}"))
    
    return resources

def create_database_subnet_resources(services, az):
    """Create database resources"""
    resources = []
    
    if services['rds']:
        resources.append(RDS(f"RDS\n{az}"))
    if services['dynamodb']:
        resources.append(Dynamodb(f"DynamoDB\n{az}"))
    if services['redshift']:
        resources.append(Redshift(f"Redshift\n{az}"))
    if services['neptune']:
        resources.append(Neptune(f"Neptune\n{az}"))
    if services['documentdb']:
        resources.append(DocumentDB(f"DocumentDB\n{az}"))
    
    return resources

def create_shared_services(services):
    """Create shared services across AZs"""
    shared = []
    
    if services['s3']:
        shared.append(S3("S3\nBucket"))
    if services['efs']:
        shared.append(EFS("EFS\nFile System"))
    if services['sns']:
        shared.append(SNS("SNS\nTopic"))
    if services['eventbridge']:
        shared.append(Eventbridge("EventBridge\nEvent Bus"))
    if services['step_functions']:
        shared.append(StepFunctions("Step Functions\nWorkflow"))
    
    # Analytics
    if services['glue']:
        shared.append(Glue("Glue\nETL"))
    if services['athena']:
        shared.append(Athena("Athena\nQuery"))
    if services['quicksight']:
        shared.append(Quicksight("QuickSight\nDashboard"))
    if services['emr']:
        shared.append(EMR("EMR\nBig Data"))
    
    # ML Services
    if services['sagemaker']:
        shared.append(Sagemaker("SageMaker\nML Platform"))
    if services['comprehend']:
        shared.append(Comprehend("Comprehend\nNLP"))
    if services['rekognition']:
        shared.append(Rekognition("Rekognition\nImage Analysis"))
    
    return shared

def create_security_services(services):
    """Create security services"""
    security = []
    
    if services['iam']:
        security.append(IAM("IAM\nIdentity"))
    if services['cognito']:
        security.append(Cognito("Cognito\nUser Pool"))
    if services['secrets']:
        security.append(SecretsManager("Secrets\nManager"))
    if services['kms']:
        security.append(KMS("KMS\nEncryption"))
    if services['certificate']:
        security.append(CertificateManager("Certificate\nManager"))
    
    return security

def create_management_services(services):
    """Create management services"""
    mgmt = []
    
    if services['cloudwatch']:
        mgmt.append(CloudwatchLogs("CloudWatch\nLogs"))
    if services['cloudtrail']:
        mgmt.append(Cloudtrail("CloudTrail\nAudit"))
    if services['config']:
        mgmt.append(Config("Config\nCompliance"))
    if services['systems_manager']:
        mgmt.append(SystemsManager("Systems\nManager"))
    if services['cloudformation']:
        mgmt.append(Cloudformation("CloudFormation\nIaC"))
    
    return mgmt

def create_comprehensive_connections(external, pub_a, pub_b, priv_a, priv_b, db_a, db_b, shared, security, mgmt):
    """Create comprehensive connections"""
    
    # External to Public
    for ext in external:
        for pub in pub_a + pub_b:
            if isinstance(pub, (ALB, NLB)):
                ext >> pub
    
    # Public to Private
    for pub in pub_a:
        for priv in priv_a:
            if isinstance(pub, (ALB, NLB)) and isinstance(priv, (EC2, Fargate)):
                pub >> priv
    
    for pub in pub_b:
        for priv in priv_b:
            if isinstance(pub, (ALB, NLB)) and isinstance(priv, (EC2, Fargate)):
                pub >> priv
    
    # Private to Database
    for priv in priv_a + priv_b:
        for db in db_a + db_b:
            if isinstance(priv, (EC2, Fargate, Lambda)):
                priv >> db
    
    # Shared service connections
    for priv in priv_a + priv_b:
        for svc in shared:
            if isinstance(priv, (Lambda, EC2, Fargate)) and isinstance(svc, (S3, SNS, SQS)):
                priv >> svc

def main():
    if len(sys.argv) < 2:
        print("Usage: python complete_diagram_generator.py 'your prompt'")
        sys.exit(1)
    
    prompt = " ".join(sys.argv[1:])
    filename = generate_architecture(prompt)
    print(f"Generated: {filename}")

if __name__ == "__main__":
    main()