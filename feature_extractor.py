from scapy.layers.inet import IP, TCP, UDP

def extract_features(packet):

    duration = 0

    protocol_type = 0
    service = 0
    flag = 0

    src_bytes = len(packet)

    dst_bytes = len(packet)

    wrong_fragment = 0
    urgent = 0

    # Protocol detection
    if packet.haslayer(TCP):
        protocol_type = 1

    elif packet.haslayer(UDP):
        protocol_type = 2

    else:
        protocol_type = 0

    # Create 41 features
    features = [
        duration,
        protocol_type,
        service,
        flag,
        src_bytes,+
        dst_bytes,
        wrong_fragment,
        urgent
    ]

    # Fill remaining features with 0
    while len(features) < 41:
        features.append(0)

    return features