"""usage: python3 inbox.py INBOX            show the current message
       python3 inbox.py INBOX send < reply.txt  send a reply and show the next message"""
import sys,urllib.request
b='' if sys.stdin.isatty() or len(sys.argv)<3 else sys.stdin.read()
print(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8931/'+sys.argv[1],data=b.encode(),method='POST')).read().decode())
