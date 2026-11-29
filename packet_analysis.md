# Packet Analysis – Basic Network Sniffer

## Testing Results

The network sniffer was tested using TCP, UDP, IPv4 ICMP, and IPv6 ICMP traffic.

| Protocol | Testing Method | Result |
|---|---|---|
| TCP | HTTPS request using curl | Successful |
| UDP | DNS lookup using nslookup | Successful |
| IPv4 ICMP | Ping using IPv4 | Successful |
| IPv6 ICMP | Ping using IPv6 | Successful |

## Observations

1. TCP packets were captured during HTTPS communication.
2. UDP packets were captured during DNS queries.
3. IPv4 ICMP Echo Request and Echo Reply packets were detected.
4. IPv6 ICMP packets were detected during IPv6 ping testing.
5. Packet source, destination, protocol, and size were analyzed.

## Conclusion

The Basic Network Sniffer successfully captured and analyzed different network protocols using Python and Scapy.