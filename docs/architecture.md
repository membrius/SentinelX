┌─────────────────────────────────────────────────────────────┐
│                     ENDPOINT SYSTEMS                       │
│─────────────────────────────────────────────────────────────│
│  Linux Servers   |   Workstations   |   Network Devices    │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ Security Events & System Logs
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    WAZUH AGENTS (HIDS)                     │
│─────────────────────────────────────────────────────────────│
│  • Authentication Monitoring                               │
│  • File Integrity Monitoring                               │
│  • Threat Detection                                        │
│  • Log Collection                                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ Forwarded Security Logs
                              ▼
┌─────────────────────────────────────────────────────────────┐
│              CENTRALIZED LOG PROCESSING LAYER              │
│─────────────────────────────────────────────────────────────│
│  Python Automation Scripts                                 │
│  --------------------------------------------------------- │
│  • Log Parsing                                             │
│  • Event Correlation                                       │
│  • Alert Enrichment                                        │
│  • Threat Classification                                   │
│  • Data Normalization                                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ Processed & Enriched Logs
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   SPLUNK SIEM PLATFORM                     │
│─────────────────────────────────────────────────────────────│
│  • Real-Time Monitoring                                    │
│  • SPL Query Analysis                                      │
│  • Dashboard Visualization                                 │
│  • Threat Hunting                                          │
│  • Incident Investigation                                  │
└─────────────────────────────────────────────────────────────┘
                              │
               ┌──────────────┴──────────────┐
               │                             │
               ▼                             ▼
┌───────────────────────┐     ┌────────────────────────────┐
│  ALERTING ENGINE      │     │ NETWORK TRAFFIC ANALYSIS   │
│───────────────────────│     │────────────────────────────│
│ • Brute Force Alerts  │     │ • Packet Inspection        │
│ • Suspicious Activity │     │ • SYN Scan Detection       │
│ • Authentication      │     │ • Traffic Anomaly Analysis │
│   Monitoring           │     │ • Protocol Analysis        │
└───────────────────────┘     └────────────────────────────┘
               │                             │
               └──────────────┬──────────────┘
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                INCIDENT RESPONSE & ANALYTICS               │
│─────────────────────────────────────────────────────────────│
│  • Security Investigations                                 │
│  • Threat Detection                                        │
│  • Log Correlation                                         │
│  • Security Reporting                                      │
│  • Continuous Monitoring                                   │
└─────────────────────────────────────────────────────────────┘