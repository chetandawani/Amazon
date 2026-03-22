from django.shortcuts import render,redirect
from ecommerceap.models import Contact,Product,OrderUpdate,Order
from .forms import PaymentForm
from django.contrib import messages
from math import ceil
from ecommerceap import key
from django.conf import settings
MERCHANT_KEY=key.MK
from django.views.decorators.csrf import csrf_exempt
from paytm import Checksum
import sys
import os
import json
import razorpay
 
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

# Create your views here.
def index(request):
    allProds=[]
    catprods=Product.objects.values('category','id')
    cats={item['category'] for item in catprods}
    for cat in cats:
        prod=Product.objects.filter(category=cat)
        n=len(prod)
        nSlides=n// 4+ ceil((n / 4)-(n // 4))
        allProds.append([prod,range(1,nSlides),nSlides])

    params={'allProds':allProds}
    if request.method=="GET":
        search= request.GET.get('filtering')
        # filterji
        if search!=None:
            filterji=Product.objects.filter(desc__icontains=search)
            params={'allProds':allProds,'search':filterji}
    return render(request,'index.html',params)

def about(request):
    return render(request,'about.html')

def contact(request):
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        desc=request.POST.get("desc")
        pnumber=request.POST.get("pnumber")
        myquery=Contact(name=name,email=email,desc=desc,phonenumber=pnumber)
        myquery.save()
        messages.info(request,"we will get back to you soon..")
        return render(request,"contact.html")


    return render(request,"contact.html")


def registration(request):
    return render(request,'registration.html')

def card(request):
    return render(request,'card.html')

from django.contrib import messages


def checkout(request):
    if request.method == "POST":
        items_json = request.POST.get('itemsJson', '')
        name = request.POST.get('name', '')
        amount = request.POST.get('amt')
        email = request.POST.get('email', '')
        address1 = request.POST.get('address1', '')
        address2 = request.POST.get('address2', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zip_code = request.POST.get('zip_code', '')
        phone = request.POST.get('phone', '')
        
        order = Order(items_json=items_json, name=name, amount=amount, email=email, address1=address1,
                        address2=address2, city=city, state=state, zip_code=zip_code, phone=phone)
        print(amount)
        order.save()
        
        update = OrderUpdate(order_id=order.order_id, update_desc="The order has been placed")
        update.save()
        
        return redirect('/payment')

    return render(request, 'checkout.html')

def Payment(request):
    form = PaymentForm()
    response_payment = {}
    
    if request.method == "POST":
        name = request.POST.get('name', '')
        amount = int(request.POST.get('amount')) * 100
        # Create RazorPay Client
        client = razorpay.Client(auth=('rzp_test_6VXGkUBvGcabS5', 'GsEtpV7Z1kgVV6a9s0505RXT'))
        # Create Order 
        response_payment = client.order.create(dict(amount=amount, currency='INR'))
        order_id = response_payment['id']
        order_status = response_payment['status']
        if order_status == 'created':
            myquery = Order(name=name, amount=amount, order_id=order_id)
            myquery.save()
            response_payment['name'] = name
            payment = response_payment

    return render(request, 'paymentstatus.html', {'form': form, 'payment': response_payment})

    
