import socket 
import time

def gnb_start_registration():
    #This is  AMF simulator's adress and port
    AMF_IP = "127.0.0.1"
    AMF_PORT = 38412
    
    print(f"[gNB]ready to lunch request for registation to AMF ({AMF_IP}:{AMF_PORT})")
    
    
    #1. Build one TCP Socket(L4 Transport Layer)
    
    # AF_INET = IPv4 , SOCK_STREAM = TCP 
    
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(5)
    
    try:
        #2. Try to execute three direction handshake connection
        
        client.connect((AMF_IP,AMF_PORT))
        print("[gNB] three direction handshake successful connected to AMF")
        
        #3. Simulate 5G NAS　Registration Message (L7 Application Layer)
        nas_msg = "GET / HTTP/1.1\r\nHost: localhost\r\n\r\n"
        client.send(nas_msg.encode())
        print(f"[gNB] sent message :{nas_msg}")
        
        
        #4 waiting AMF response( simulate Registration Accept)
        response = client.recv(1024).decode()
        assert "200 OK" in response, f"test fail! expected to received 200 ok instead received :{response[:20]}"
        
        print("[Assertion Passed]: Sucessfully recived 200 OK, AMF working.")
    except AssertionError as ae:
        print(f"[Assertion Failed]: {ae}")
        return False
    except ConnectionRefusedError:
        print("[Failed] connection refused : AMF service might not opened")
    except socket.timeout:
        print("[Failed] connection timeout: path is not valid")
    except Exception as e :
        print(f"[ERROR]: error happening: {e}")
    
    finally:
        #5. fourth handshake close connection
        client.close()
        print("[gNB] connection closed")
        
if __name__ == "__main__":
    gnb_start_registration()
        