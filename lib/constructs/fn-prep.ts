import * as cdk from 'aws-cdk-lib/core';
import { Construct } from 'constructs';
import * as lambda from "aws-cdk-lib/aws-lambda";
import * as ddb from "aws-cdk-lib/aws-dynamodb"
import * as iam from 'aws-cdk-lib/aws-iam';

export interface LambdaProps {
    envName: string,
    table: ddb.Table,
}

export class PrepFnConstruct extends Construct {
    public readonly fn: lambda.Function

    constructor(scope: Construct, id: string, props: LambdaProps) {
        super(scope, id);

        const role = new iam.Role(this, 'PrepFnRole', {
            assumedBy: new iam.ServicePrincipal('lambda.amazonaws.com'),
        });

        this.fn = new lambda.DockerImageFunction(this, "PrepFn", {
            functionName: `GarimppPrep-${props.envName}`,
            code: lambda.DockerImageCode.fromImageAsset("./images/prep"),
            memorySize: 1024,
            role: role,
            timeout: cdk.Duration.minutes(15),
            architecture: lambda.Architecture.X86_64,
            loggingFormat: lambda.LoggingFormat.JSON,
            environment: {
                AWS_DDB_TABLE: props.table.tableName
            }
        });

        props.table.grantReadWriteData(role)
    
    }
}