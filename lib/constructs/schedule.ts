import { Construct } from 'constructs';
import * as sfn from 'aws-cdk-lib/aws-stepfunctions';
import * as events from 'aws-cdk-lib/aws-events';
import * as targets from 'aws-cdk-lib/aws-events-targets';

export interface ScheduleProps {
    envName: string,
    stateMachine: sfn.StateMachine 
}

export class ScheduleConstruct extends Construct {

    constructor(scope: Construct, id: string, props: ScheduleProps) {
        super(scope, id);

        new events.Rule(this, 'ScheduleRule', {
            schedule: events.Schedule.cron({
                minute: '0',
                hour: '12'
            }),
            targets: [new targets.SfnStateMachine(props.stateMachine)],
        })
    }
}