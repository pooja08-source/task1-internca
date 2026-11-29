# Basic Network Sniffer

## Project Overview
A Basic Network Sniffer developed using Python and Scapy to capture and analyze live network packets. It identifies common network protocols and displays packet information.

## Features
- Live network packet capturing
- TCP packet detection
- UDP packet detection
- IPv4 ICMP detection
- IPv6 ICMP detection
- Source and destination IP address identification
- Source and destination port identification
- Packet size analysis
- Payload preview
- Protocol-wise packet count summary

## Technologies Used
- Python
- Scapy
- Npcap

## Project Structure

```text
Task1/
│
├── network_sniffer.py
├── requirements.txt
├── README.md
├── packet_analysis.md
│
└── evidence/
    ├── tcp_test.png
    ├── udp_test.png
    ├── icmp_test.png
    └── icmpv6_test.png
```

## Installation

1. Install Python.
2. Install Npcap on Windows.
3. Install the required Python package:

```bash
pip install -r requirements.txt
```

## How to Run

Open PowerShell in the project folder and execute:

```bash
python network_sniffer.py
```

The program starts capturing packets through the Wi-Fi interface.

Press `Ctrl + C` to stop packet capturing and display the protocol summary.

## Testing

The following commands can be used to generate network traffic:

**TCP Test**
```powershell
curl.exe https://example.com
```

**UDP Test**
```powershell
nslookup google.com
```

**IPv4 ICMP Test**
```powershell
ping -4 -n 4 8.8.8.8
```

**IPv6 ICMP Test**
```powershell
ping -6 -n 4 2001:4860:4860::8888
```

## Expected Output

The program displays packet information and a final summary containing the total number of captured packets and protocol-wise counts.

## Conclusion

This project demonstrates live network packet capturing and basic protocol analysis using Python and Scapy. It helps understand network communication and the structure of different network packets.