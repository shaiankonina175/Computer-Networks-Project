# -*- coding: utf-8 -*-
"""
Created on Sat Jan  3 16:46:56 2026

@author: shaia
"""

import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox

class ChatClientGUI:
    def __init__(self, host='127.0.0.1', port=5555):
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            self.client_socket.connect((host, port))
        except Exception as e:
            print(f"Connection failed: {e}")
            return

        # הקמת החלון הגרפי
        self.root = tk.Tk()
        self.root.title("Chat Project - Group 03")

        # אזור התצוגה של ההודעות
        self.chat_area = scrolledtext.ScrolledText(self.root, state='disabled', width=50, height=20)
        self.chat_area.pack(padx=10, pady=10)

        # תיבת הקלט להודעה
        self.msg_entry = tk.Entry(self.root, width=40)
        self.msg_entry.pack(padx=10, pady=5, side=tk.LEFT)
        self.msg_entry.bind("<Return>", lambda event: self.send_msg()) # שליחה ב-Enter

        # כפתור שליחה
        self.send_button = tk.Button(self.root, text="Send", command=self.send_msg)
        self.send_button.pack(padx=10, pady=5, side=tk.LEFT)

        # הפעלת Thread לקבלת הודעות מהשרת כדי שהחלון לא ייתקע
        thread = threading.Thread(target=self.receive_msg, daemon=True)
        thread.start()

        self.root.mainloop()

    def send_msg(self):
        message = self.msg_entry.get()
        if message:
            try:
                self.client_socket.send(message.encode('utf-8'))
                self.msg_entry.delete(0, tk.END)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to send: {e}")

    def receive_msg(self):
        while True:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                if not message: break
                
                # עדכון הממשק הגרפי (חייב להשתמש ב-after או state)
                self.chat_area.configure(state='normal')
                self.chat_area.insert(tk.END, message + "\n")
                self.chat_area.configure(state='disabled')
                self.chat_area.yview(tk.END)
            except:
                break

if __name__ == "__main__":
    ChatClientGUI()