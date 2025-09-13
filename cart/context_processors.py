from .cart import Cart

def cart(request):
    return {'cart':Cart(request)}  #  این باعث میشود مه فایل کارت دای پای از کل پروژه قابل استفاده باشد