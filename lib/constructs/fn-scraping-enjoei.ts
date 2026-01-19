import * as cdk from 'aws-cdk-lib/core';
import { Construct } from 'constructs';
import * as lambda from "aws-cdk-lib/aws-lambda";
import * as iam from 'aws-cdk-lib/aws-iam';

export interface LambdaProps {
    envName: string,
}

export class WebScrapingEnjoeiFnConstruct extends Construct {
    public readonly fn: lambda.Function

    constructor(scope: Construct, id: string, props: LambdaProps) {
        super(scope, id);

        const role = new iam.Role(this, 'WebScrapingEnjoeiFnRole', {
            assumedBy: new iam.ServicePrincipal('lambda.amazonaws.com'),
        });

        this.fn = new lambda.DockerImageFunction(this, "WebScrapingEnjoeiFn", {
            functionName: `GarimppWebScraping-Enjoei-${props.envName}`,
            code: lambda.DockerImageCode.fromImageAsset("./images/scraping-enjoei"),
            memorySize: 1024,
            role: role,
            timeout: cdk.Duration.minutes(15),
            architecture: lambda.Architecture.X86_64,
            loggingFormat: lambda.LoggingFormat.JSON,
        });

    }
}