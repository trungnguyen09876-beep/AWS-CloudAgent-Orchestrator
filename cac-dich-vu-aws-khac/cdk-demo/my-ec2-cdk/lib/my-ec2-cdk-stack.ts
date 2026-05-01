import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as ec2 from 'aws-cdk-lib/aws-ec2';

export class MyEc2CdkStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // Tạo VPC mặc định
    const vpc = new ec2.Vpc(this, 'MyVpc', {
      maxAzs: 2, // Sử dụng 2 Availability Zones
    });

    // Tạo EC2 instance
    const instance = new ec2.Instance(this, 'MyInstance', {
      vpc,
      instanceType: ec2.InstanceType.of(
        ec2.InstanceClass.T2,
        ec2.InstanceSize.MICRO
      ),
      machineImage: ec2.MachineImage.latestAmazonLinux2023(),
    });

    // Mở cổng SSH (port 22)
    instance.connections.allowFromAnyIpv4(ec2.Port.tcp(22), 'Allow SSH access');
  }
}