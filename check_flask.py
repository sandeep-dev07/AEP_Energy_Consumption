from app import app

if __name__ == '__main__':
    client = app.test_client()
    routes = ['/', '/data-loading', '/eda']
    for route in routes:
        rv = client.get(route)
        print('===', route, rv.status_code)
        if rv.status_code != 200:
            print(rv.data.decode('utf-8')[:2000])
