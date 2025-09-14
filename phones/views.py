# phones/views.py
from django.shortcuts import render, get_object_or_404
from .models import Phone

def catalog(request):
    sort_by = request.GET.get('sort', 'name')

    phones = Phone.objects.all()

    if sort_by == 'min_price':
        phones = phones.order_by('price')
    elif sort_by == 'max_price':
        phones = phones.order_by('-price')
    else:
        phones = phones.order_by('name')

    context = {
        'phones': phones,
    }
    return render(request, 'catalog.html', context)

def phone_detail(request, slug):
    phone = get_object_or_404(Phone, slug=slug)
    context = {'phone': phone}
    return render(request, 'phone_detail.html', context)