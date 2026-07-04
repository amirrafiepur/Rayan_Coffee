from django.shortcuts import render

# TODO: swap this dummy data for a real query once Category/MenuItem models exist:
#   categories = Category.objects.prefetch_related('items').all()
def home(request):
    categories = [
        {
            'slug': 'hot-drinks',
            'name': 'نوشیدنی گرم',
            'items': [
                {'name': 'هات چاکلت', 'description': 'کلاسیک، فندوق، نارگیل', 'price': 245},
                {'name': 'چای ماسالا', 'description': 'کلاسیک، فندوق، نارگیل', 'price': 250},
                {'name': 'شیر کاکائو', 'description': None, 'price': 225},
            ],
        },
        {
            'slug': 'cold-coffee-bar',
            'name': 'کافئین بار سرد',
            'items': [
                {'name': 'آیس آمریکانو', 'description': None, 'price': 185},
                {'name': 'آیس لاته', 'description': None, 'price': 270},
                {'name': 'آیس موکا', 'description': None, 'price': 310},
            ],
        },
        {
            'slug': 'cakes',
            'name': 'کیک',
            'items': [
                {'name': 'کیک هویج گردو', 'description': None, 'price': 220},
                {'name': 'کیک شکلاتی', 'description': None, 'price': 225},
            ],
        },
        {
            'slug': 'burgers',
            'name': 'برگر',
            'items': [
                {'name': 'برگر کلاسیک', 'description': '۱۸۰ گرم گوشت گوساله دست‌ساز، پنیر گودا، بیکن، خیارشور، سالاد', 'price': 640},
                {'name': 'مک رایان', 'description': '۳۶۰ گرم گوشت گوساله دست‌ساز، پنیر گودا، بیکن، فرچ، ۳۰۰ گرم سیب‌زمینی', 'price': 1535},
            ],
        },
    ]
    return render(request, 'menu/home.html', {'categories': categories})
