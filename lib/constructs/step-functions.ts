import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import * as sfn from 'aws-cdk-lib/aws-stepfunctions';
import * as tasks from 'aws-cdk-lib/aws-stepfunctions-tasks';

export interface LambdaProps {
    envName: string,
    prepFn: lambda.IFunction;
    webScrapingFns: Array<{
        name: string,
        fn: lambda.Function
    }>,
    reportFn: lambda.IFunction;
}

export class StepFunctionsConstruct extends Construct {
    public readonly stateMachine: sfn.StateMachine;

    constructor(scope: Construct, id: string, props: LambdaProps) {
        super(scope, id);

        const prepTask = new tasks.LambdaInvoke(this, 'PrepTask', {
            lambdaFunction: props.prepFn,
            outputPath: '$.Payload'
        });

        const parallel = new sfn.Parallel(this, 'WebScrapingParallel', {
            resultPath: '$.products'
        });

        props.webScrapingFns.forEach((scrap, index) => {
            const name = scrap.name.toUpperCase();
            parallel.branch(
                new tasks.LambdaInvoke(this, `WebScrapingTask-${name}`, {
                    lambdaFunction: scrap.fn,
                    payload: sfn.TaskInput.fromJsonPathAt('$'),
                    outputPath: '$.Payload'
                })
            );
        });

        const reportTask = new tasks.LambdaInvoke(this, 'ReportTask', {
            lambdaFunction: props.reportFn,
            payload: sfn.TaskInput.fromObject({
                user: sfn.JsonPath.objectAt('$.user'),
                queries: sfn.JsonPath.listAt('$.queries'),
                products: sfn.JsonPath.listAt('$.products')
            }),
            outputPath: '$.Payload'
        });

        const userMap = new sfn.Map(this, 'UserMap', {
            itemsPath: sfn.JsonPath.stringAt('$.users'),
            resultPath: sfn.JsonPath.DISCARD
        });

        userMap.itemProcessor(
            sfn.Chain
                .start(parallel)
                .next(reportTask),
            { mode: sfn.ProcessorMode.INLINE }
        );

        this.stateMachine = new sfn.StateMachine(this, 'StateMachine', {
            stateMachineName: `GarimppStateMachine-${props.envName}`,
            definition: prepTask.next(userMap),
            timeout: cdk.Duration.minutes(15)
        });

        props.prepFn.grantInvoke(this.stateMachine);
        props.reportFn.grantInvoke(this.stateMachine);
        props.webScrapingFns.forEach(scrap => scrap.fn.grantInvoke(this.stateMachine));
    }
}