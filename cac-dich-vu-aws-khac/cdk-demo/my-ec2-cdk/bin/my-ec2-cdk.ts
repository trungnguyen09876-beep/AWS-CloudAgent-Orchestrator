#!/usr/bin/env node
import * as cdk from 'aws-cdk-lib';
import { MyEc2CdkStack } from '../lib/my-ec2-cdk-stack';

const app = new cdk.App();
new MyEc2CdkStack(app, 'MyEc2CdkStack');