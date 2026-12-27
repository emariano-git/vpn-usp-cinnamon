#!/usr/bin/python3
import sys
assert sys.argv[-1] in ("123456","987654")
import getpass,signal,time
s=getpass.getpass('VPN account password: ')
if s!='simulacao':
    print('Could not authenticate to gateway.')
else:
    print('INFO: Tunnel is up and running.')
    time.sleep(30)
