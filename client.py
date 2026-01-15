# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 14:43:48 2025

@author: shaia
"""

import socket
import threading

def receive_messages(client_socket):
    """Function to run in the background and wait for incoming messages"""
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if message:
                print(f"\n{message}")
                print("Send message (target:message): ", end="")
        except:
            print("\n[SYSTEM] Connection to server lost.") [cite: 66]
            break

def start_client():
    # Create TCP Socket [cite: 47, 59]
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect(('127.0.0.1', 5555))
    except:
        print("Could not connect to server. Make sure the server is running.")
        return

    username = input("Enter your username: ")
    client.send(username.encode('utf-8'))

    # Start thread for receiving messages [cite: 61, 62]
    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.daemon = True 
    thread.start()

    print("Instructions: To send a message type 'username:message'. Type 'quit' to exit.")
    
    while True:
        msg = input("Send message (target:message): ")
        if msg.lower() == 'quit':
            break
        if msg:
            client.send(msg.encode('utf-8'))

    client.close()

if __name__ == "__main__":
    start_client()