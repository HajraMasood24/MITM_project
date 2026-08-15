# MITM-X: Man-in-the-Middle Attack System
A complete Man-in-the-Middle (MITM) attack system built with Python and Flask. Intercepts HTTP traffic between two devices using ARP spoofing, iptables redirection, and a web-based dashboard for real-time message control.

## Overview
This project demonstrates how unencrypted HTTP communication can be intercepted and manipulated on a local network. The attacker positions themselves between a sender and receiver, allowing interception, modification, forwarding, or blocking of messages in real-time.
The system is built for educational purposes to raise awareness about network security vulnerabilities and the importance of encryption.

## Features
- Network discovery using ARP requests to identify active devices
- Target selection (Sender/Receiver) via dashboard
- ARP spoofing for traffic redirection
- Real-time message interception
- Live message editing before forwarding
- Message dropping (blocking)
- Web-based attack dashboard for monitoring and control
- Message logging for all intercepted traffic
  
## Technologies Used
- Kali Linux – Attacker operating system
- Python 3 – Backend development
- Flask – Web framework for dashboard and applications
- Scapy – Network discovery (ARP scanning)
- arpspoof (dsniff) – ARP cache poisoning
- iptables – Traffic redirection
- HTML, CSS, JavaScript – Dashboard user interface
  
## System Architecture
### Main Components
- Sender Application (Port 5005) – Sends messages to receiver
- Receiver Application (Port 5001) – Receives incoming messages
- Attacker Dashboard (Port 5000) – Intercepts and controls traffic
### How the Components Interact
The sender sends a message which is intercepted by the attacker machine due to ARP spoofing. The message is displayed in the dashboard queue. The attacker can then choose to forward, edit, or drop the message before it reaches the receiver.

## How It Works
### Step 1: Network Discovery
The dashboard scans the local network using ARP requests to identify all active devices. Each device responds with its IP and MAC address.
### Step 2: Target Selection
The attacker selects one device as the Sender and another as the Receiver through the dashboard interface.
### Step 3: Attack Initialization
When the attack starts:
- IP forwarding is enabled on Kali
- An iptables rule redirects traffic from port 5001 to port 5000
- ARP spoofing poisons the ARP caches of both target devices
### Step 4: Traffic Interception
Due to poisoned ARP entries, traffic destined for the receiver is redirected through Kali.
### Step 5: Attacker Decision
The intercepted message appears in the dashboard queue. The attacker can:
- Forward – Send the message unchanged
- Edit and Forward – Modify the message before forwarding
- Drop – Delete the message entirely
### Step 6: Final Delivery
The receiver gets the original message, a modified version, or nothing at all — depending on the attacker's decision.

## Setup Instructions
### Prerequisites
- Kali Linux (attacker machine)
- Two devices (sender and receiver) on the same network
- Python 3.8 or higher
- Flask
- Scapy
- dsniff (for arpspoof)
