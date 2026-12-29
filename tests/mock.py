#!/usr/bin/python3
import sys
assert sys.argv[1]=="-c" and len(sys.argv)==4
assert sys.argv[-1]=="orion.uspnet.usp.br:31443"
assert sys.argv[2].startswith('/proc/self/fd/')
assert open(sys.argv[2]).read().strip() in ['username = 123456','username = 987654']
import getpass,signal,time
s=getpass.getpass('VPN account password: ')
if s=='posterior':
    print('INFO: Connected to gateway.')
    print('INFO: Authenticated.')
    print('ERROR: pppd: An immediately fatal error of some kind occurred.')
elif s!='simulacao':
    print('Could not authenticate to gateway.')
else:
    print('INFO: Interface ppp7 is UP.')
    print('INFO: Tunnel is up and running.')
    time.sleep(30)
