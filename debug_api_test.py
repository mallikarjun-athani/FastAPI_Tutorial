import json
import urllib.request
import urllib.error

def test_get():
    url = 'http://127.0.0.1:8000/products/'
    req = urllib.request.Request(url, method='GET')
    try:
        with urllib.request.urlopen(req) as res:
            print('GET', res.status)
            print(res.read().decode())
    except urllib.error.HTTPError as e:
        print('GET ERROR', e.code)
        print(e.read().decode())


def test_post():
    url = 'http://127.0.0.1:8000/products/'
    data = json.dumps({
        'id': 3,
        'name': 'Pen',
        'description': 'A black pen',
        'price': 10,
        'quantity': 2,
    }).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req) as res:
            print('POST', res.status)
            print(res.read().decode())
    except urllib.error.HTTPError as e:
        print('POST ERROR', e.code)
        print(e.read().decode())


def test_put():
    url = 'http://127.0.0.1:8000/products/3'
    data = json.dumps({
        'id': 3,
        'name': 'Pen Updated',
        'description': 'A black pen',
        'price': 12,
        'quantity': 3,
    }).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'}, method='PUT')
    try:
        with urllib.request.urlopen(req) as res:
            print('PUT', res.status)
            print(res.read().decode())
    except urllib.error.HTTPError as e:
        print('PUT ERROR', e.code)
        print(e.read().decode())


def test_delete():
    url = 'http://127.0.0.1:8000/products/3'
    req = urllib.request.Request(url, method='DELETE')
    try:
        with urllib.request.urlopen(req) as res:
            print('DELETE', res.status)
            print(res.read().decode())
    except urllib.error.HTTPError as e:
        print('DELETE ERROR', e.code)
        print(e.read().decode())

if __name__ == '__main__':
    test_get()
    test_post()
    test_put()
    test_delete()
