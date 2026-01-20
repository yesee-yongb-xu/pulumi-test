import pulumi
import pulumi_aws as aws

# 1. VPC
vpc = aws.ec2.Vpc(
    "mini-vpc",
    cidr_block="10.0.0.0/16",
    enable_dns_support=True,
    enable_dns_hostnames=True,
)

# 2. Internet Gateway
igw = aws.ec2.InternetGateway(
    "vpc-igw",
    vpc_id=vpc.id,
)

# 3. Subnets
public_subnet = aws.ec2.Subnet(
    "public-subnet",
    vpc_id=vpc.id,
    cidr_block="10.0.1.0/24",
    map_public_ip_on_launch=True,
)

private_subnet = aws.ec2.Subnet(
    "private-subnet",
    vpc_id=vpc.id,
    cidr_block="10.0.2.0/24",
)

# 4. Route Tables
public_rt = aws.ec2.RouteTable(
    "public-rt",
    vpc_id=vpc.id,
    routes=[
        aws.ec2.RouteTableRouteArgs(
            cidr_block="0.0.0.0/0",
            gateway_id=igw.id,
        )
    ],
)

aws.ec2.RouteTableAssociation(
    "public-rta",
    subnet_id=public_subnet.id,
    route_table_id=public_rt.id,
)

# 5. Security Groups

# Web SG: allow 443 from internet
web_sg = aws.ec2.SecurityGroup(
    "web-sg",
    vpc_id=vpc.id,
    ingress=[
        aws.ec2.SecurityGroupIngressArgs(
            protocol="tcp",
            from_port=443,
            to_port=443,
            cidr_blocks=["0.0.0.0/0"],
        )
    ],
    egress=[
        aws.ec2.SecurityGroupEgressArgs(
            protocol="-1",
            from_port=0,
            to_port=0,
            cidr_blocks=["0.0.0.0/0"],
        )
    ],
)

# DB SG: only allow from web SG
db_sg = aws.ec2.SecurityGroup(
    "db-sg",
    vpc_id=vpc.id,
    ingress=[
        aws.ec2.SecurityGroupIngressArgs(
            protocol="tcp",
            from_port=5432,
            to_port=5432,
            security_groups=[web_sg.id],
        )
    ],
)

# 6. EC2 instances (AMI 用 placeholder，preview 不會真的驗證)
ami = "ami-12345"

web_instance = aws.ec2.Instance(
    "web-instance",
    instance_type="t3.micro",
    subnet_id=public_subnet.id,
    ami=ami,
    vpc_security_group_ids=[web_sg.id],
)

db_instance = aws.ec2.Instance(
    "db-instance",
    instance_type="t3.micro",
    subnet_id=private_subnet.id,
    ami=ami,
    vpc_security_group_ids=[db_sg.id],
)

pulumi.export("vpc_id", vpc.id)
pulumi.export("web_subnet", public_subnet.id)
pulumi.export("private_subnet", private_subnet.id)

