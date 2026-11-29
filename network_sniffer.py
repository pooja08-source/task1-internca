
from scapy.all import (
    sniff,
    IP,
    IPv6,
    TCP,
    UDP,
    ICMP,
    ICMPv6EchoRequest,
    ICMPv6EchoReply,
    ICMPv6Unknown,
    Raw
)
from datetime import datetime


packet_count = 0

protocol_counts = {
    "TCP": 0,
    "UDP": 0,
    "ICMP": 0,
    "ICMPv6": 0,
    "OTHER": 0
}


def analyze_packet(packet):
    global packet_count

    packet_count += 1

    # Identify protocol
    if packet.haslayer(TCP):
        protocol = "TCP"
        protocol_counts["TCP"] += 1

    elif packet.haslayer(UDP):
        protocol = "UDP"
        protocol_counts["UDP"] += 1

    elif packet.haslayer(ICMP):
        protocol = "ICMP"
        protocol_counts["ICMP"] += 1

    elif (
        packet.haslayer(ICMPv6EchoRequest)
        or packet.haslayer(ICMPv6EchoReply)
        or packet.haslayer(ICMPv6Unknown)
    ):
        protocol = "ICMPv6"
        protocol_counts["ICMPv6"] += 1

    else:
        protocol = "OTHER"
        protocol_counts["OTHER"] += 1

    # Display only selected packet information
    print(
        f"Packet: {packet_count} | "
        f"Protocol: {protocol} | "
        f"Size: {len(packet)} bytes"
    )


def show_summary():
    print("\n" + "=" * 50)
    print("          NETWORK SNIFFER SUMMARY")
    print("=" * 50)

    print(f"Total Packets Captured : {packet_count}")

    print("-" * 50)

    for protocol, count in protocol_counts.items():
        print(f"{protocol:10} : {count}")

    print("=" * 50)


def start_sniffer():
    print("=" * 50)
    print("          BASIC NETWORK SNIFFER")
    print("=" * 50)
    print("Interface: Wi-Fi")
    print("Starting live packet capture...")
    print("Press CTRL+C to stop capturing.")
    print("=" * 50)

    try:
        sniff(
            iface="Wi-Fi",
            prn=analyze_packet,
            store=False
        )

    except KeyboardInterrupt:
        print("\nPacket capture stopped.")

    except Exception as error:
        print(f"\nError Occurred: {error}")

    finally:
        show_summary()


if __name__ == "__main__":
    start_sniffer()
