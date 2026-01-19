import * as cdk from 'aws-cdk-lib/core';
import { Construct } from 'constructs';
import * as lambda from "aws-cdk-lib/aws-lambda";
import * as ddb from "aws-cdk-lib/aws-dynamodb"
import * as iam from 'aws-cdk-lib/aws-iam';

export interface FnProps {
    envName: string,
    table: ddb.Table,
    email: {
        fromAddress: string,
        fromName: string
    }
}

export class ReportFnConstruct extends Construct {
    public readonly fn: lambda.Function

    constructor(scope: Construct, id: string, props: FnProps) {
        super(scope, id);

        const role = new iam.Role(this, 'ReportFnRole', {
            assumedBy: new iam.ServicePrincipal('lambda.amazonaws.com'),
        });

        role.addToPolicy(new iam.PolicyStatement({
            actions: ['ses:SendEmail', 'ses:SendRawEmail'],
            resources: ['*'],
            conditions: {
            StringEquals: {
                'ses:FromAddress': props.email.fromAddress
            }
            }
        }));

        this.fn = new lambda.DockerImageFunction(this, "ReportFn", {
            functionName: `GarimppReport-${props.envName}`,
            code: lambda.DockerImageCode.fromImageAsset("./images/report"),
            memorySize: 1024,
            role: role,
            timeout: cdk.Duration.minutes(15),
            architecture: lambda.Architecture.X86_64,
            loggingFormat: lambda.LoggingFormat.JSON,
            environment: {
                AWS_DDB_TABLE: props.table.tableName,
                EMAIL_FROM_ADDRESS: props.email.fromAddress,
                EMAIL_FROM_NAME: props.email.fromName
            }
        });

        props.table.grantReadWriteData(role)

    }
}