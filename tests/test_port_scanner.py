from src.port_scanner import scan_ports
def test_scan_localhost_common_ports():
    # This test assumes localhost may have some ports; it should run without error
    results = scan_ports('127.0.0.1', [80, 22], workers=10)
    assert isinstance(results, list)
