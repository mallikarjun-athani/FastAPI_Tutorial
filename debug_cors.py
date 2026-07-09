import urllib.request
import urllib.error

url = 'http://127.0.0.1:8000/products/'
req = urllib.request.Request(url, method='OPTIONS', headers={
    'Origin': 'http://localhost:3000',
    'Access-Control-Request-Method': 'POST',
    'Access-Control-Request-Headers': 'content-type',
})
try:
    with urllib.request.urlopen(req) as res:
        print('STATUS', res.status)
        print('HEADERS')
        for k, v in res.getheaders():
            if 'access-control' in k.lower():
                print(k + ': ' + v)
except urllib.error.HTTPError as e:
    print('ERROR', e.code)
    print(e.read().decode())
