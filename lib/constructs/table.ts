import * as cdk from 'aws-cdk-lib/core';
import { Construct } from 'constructs';
import * as ddb from "aws-cdk-lib/aws-dynamodb"

export interface TableProps {
    envName: string
}

export class TableConstruct extends Construct {
    public readonly table: ddb.Table;

    constructor(scope: Construct, id: string, props: TableProps) {
        super(scope, id);

        this.table = new ddb.Table(this, 'Table', {
            tableName: `GarimppTable-${props.envName}`,
            partitionKey: {
                name: 'pk',
                type: ddb.AttributeType.STRING
            },
            sortKey: {
                name: "sk",
                type: ddb.AttributeType.STRING
            },
            billingMode: ddb.BillingMode.PAY_PER_REQUEST,
            removalPolicy: cdk.RemovalPolicy.RETAIN,
        });
    }
}