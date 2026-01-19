import * as cdk from 'aws-cdk-lib/core';
import { Construct } from 'constructs';
import { TableConstruct } from './constructs/table';
import { ScheduleConstruct } from './constructs/schedule';
import { PrepFnConstruct } from './constructs/fn-prep';
import { WebScrapingEnjoeiFnConstruct  } from './constructs/fn-scraping-enjoei';
import { ReportFnConstruct } from './constructs/fn-report';
import { StepFunctionsConstruct } from './constructs/step-functions';

export interface GarimppProps extends cdk.StackProps {
  envName: string,
  email: {
    fromAddress: string,
    fromName: string
  }
}

export class GarimppStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props: GarimppProps) {
    super(scope, id, props);

    const tableConstruct = new TableConstruct(this, "TableConstruct", {envName: props.envName});

    const prepFnConstruct = new PrepFnConstruct(this, "PrepFnConstruct", {
      envName: props.envName,
      table: tableConstruct.table
    })

    const webScrapingEnjoeiFnConstruct = new WebScrapingEnjoeiFnConstruct(this, "WebScrapingEnjoeiFnConstruct", {
      envName: props.envName
    })

    const reportFnConstruct = new ReportFnConstruct(this, "ReportFnConstruct", {
      envName: props.envName,
      email: props.email,
      table: tableConstruct.table
    })

    const sfnConstruct = new StepFunctionsConstruct(this, "StepFunctionsConstruct", {
      envName: props.envName,
      prepFn: prepFnConstruct.fn,
      webScrapingFns: [
        { name: "Enjoei", fn: webScrapingEnjoeiFnConstruct.fn }
      ],
      reportFn: reportFnConstruct.fn
    })

    new ScheduleConstruct(this, "ScheduleConstruct", {
      envName: props.envName,
      stateMachine: sfnConstruct.stateMachine
    })

    cdk.Tags.of(this).add('Project', 'Garimpp')
    cdk.Tags.of(this).add('Enviroment', props.envName)
    cdk.Tags.of(this).add('CreatedBy', 'AWS CDK')
    cdk.Tags.of(this).add('UpdateDate', new Date().toISOString())

  }
}
