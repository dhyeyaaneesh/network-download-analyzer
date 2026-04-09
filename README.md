# Automated Network Download Analyzer

## Description
This project implements a TCP-based client-server system that performs automated file downloads and analyzes network throughput patterns over time.

## Features
- Scheduled automated downloads
- Throughput measurement (KB/s)
- Logging of download speeds
- Statistical analysis (avg, max, min)
- Pattern visualization using graphs
- Identification of busiest hour (highest congestion)

## Technologies Used
- Python
- Socket Programming (TCP)
- Multithreading
- Matplotlib

## Design
- TCP ensures reliable and ordered file transfer.
- Multithreading handles multiple clients simultaneously.
- Logging stores throughput data for analysis.
- Visualization helps to easily observe network congestion patterns.
- Lowest speed = busiest hour because congestion reduces throughput.
