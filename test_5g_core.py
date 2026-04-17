import socket
import pytest
from logger_config import get_logger


logger = get_logger("5G_Test")

@pytest.fixture

def amf_connection():
    logger.info("Building connection with AMF")
    
    """
    Setup: Before execute every test case , set up connection
    """
    AMF_IP = "127.0.0.1"
    AMF_PORT = 38412
    
    client = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
    client.settimeout(3)
    client.connect((AMF_IP, AMF_PORT))
    
    #put connection to test function
    
    yield client
    logger.info("Testing complete, Close connection")
    client.close
    
    
    
#Second part : Parameterize

@pytest.mark.parametrize("ue_id", ["UE_001","UE_002","UE_ERROR_999"])
def test_ue_registration_flow(amf_connection, ue_id):
    """
    Test different UE ID's procedure
    """
    logger.info("Start to execute UE registration test case")
    #construct message
    nas_msg = f"GET /?ue_id={ue_id} HTTP/1.1\r\nHost: localhost\r\n\r\n"
    amf_connection.send(nas_msg.encode())
    
    #recived response
    
    response = amf_connection.recv(1024).decode()
    
    #assertion
    
    if "200 OK" in response:
        logger.info("Registration success ! received 200 OK")
        
    else:
        logger.error("registration failed! didin't recived expected response")
    assert "200 OK" in response