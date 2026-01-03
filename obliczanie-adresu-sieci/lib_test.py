import ipaddress
import pytest

from lib import adres_sieci


def test_adres_sieci_examples():
    # original examples from the repository
    assert adres_sieci("192.168.12.13", 22) == "192.168.12.0"
    assert adres_sieci("10.0.0.1", 8) == "10.0.0.0"
    assert adres_sieci("172.16.0.5", 12) == "172.16.0.0"
    assert adres_sieci("192.168.1.1", 24) == "192.168.1.0"


@pytest.mark.parametrize(
    "ip,mask",
    [
        ("192.168.12.13", 0),
        ("192.168.12.13", 1),
        ("192.168.12.13", 7),
        ("192.168.12.13", 8),
        ("192.168.12.13", 9),
        ("192.168.12.13", 22),
        ("192.168.12.13", 24),
        ("192.168.12.13", 31),
        ("192.168.12.13", 32),
        ("0.0.0.0", 0),
        ("0.0.0.0", 32),
        ("255.255.255.255", 0),
        ("255.255.255.255", 24),
        ("255.255.255.255", 32),
        ("1.2.3.4", 16),
        ("10.10.10.10", 12),
        ("172.31.255.254", 16),
    ],
)
def test_adres_sieci_various_masks(ip, mask):
    """For a variety of IPs and masks, compare against ipaddress.ip_network result."""
    expected = str(ipaddress.ip_network(f"{ip}/{mask}", strict=False).network_address)
    assert adres_sieci(ip, mask) == expected


def test_many_random_cases():
    """Generate many combinations of IPs and masks and compare to ipaddress."""
    # craft a small set of octet values to create many addresses deterministically
    octets = [0, 1, 2, 10, 100, 127, 128, 192, 200, 255]
    cases = []
    for a in octets:
        for b in octets:
            for c in [0, 1, 13, 255]:
                for d in [0, 1, 254, 255]:
                    cases.append(f"{a}.{b}.{c}.{d}")

    masks = [0, 1, 7, 8, 9, 15, 16, 23, 24, 25, 31, 32]

    for ip in cases:
        for mask in masks:
            expected = str(
                ipaddress.ip_network(f"{ip}/{mask}", strict=False).network_address
            )
            assert adres_sieci(ip, mask) == expected
