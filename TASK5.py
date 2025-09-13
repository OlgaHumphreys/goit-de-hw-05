{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Create Topics",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/create_topics.py",
      "console": "integratedTerminal"
    },
    {
      "name": "Run Processor",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/processor.py",
      "console": "integratedTerminal"
    },
    {
      "name": "Run Alerts Consumer",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/alerts_consumer.py",
      "console": "integratedTerminal"
    },
    {
      "name": "Run Sensor (A)",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/sensor.py",
      "console": "integratedTerminal",
      "env": { "SENSOR_ID": "sensorA" }
    },
    {
      "name": "Run Sensor (B)",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/sensor.py",
      "console": "integratedTerminal",
      "env": { "SENSOR_ID": "sensorB" }
    }
  ],
  "compounds": [
    {
      "name": "Start: Processor + Alerts + 2 Sensors",
      "configurations": [
        "Run Processor",
        "Run Alerts Consumer",
        "Run Sensor (A)",
        "Run Sensor (B)"
      ],
      "stopAll": true
    }
  ]
}

