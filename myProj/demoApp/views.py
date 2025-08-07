from django.shortcuts import render, HttpResponse

# Create your views here.
def homePage(request):
    context = {
        'name': 'msv',
        'sId': 102,
        'emailId': 'msv@gmail.com',
        'phNo': 987654420
    }
    return render(request, 'index.html', context)

def aboutUs(request):
    return render(request, 'about.html')

def contactUs(req):
    return render(req, 'contact.html')

def service(req):
    return render(req, 'service.html')

def SI(req):
    if req.method == 'POST':
        n1 = int(req.POST['PI'])
        n2 = int(req.POST['time'])
        n3 = int(req.POST['ROI'])
        res = (n1 * n2 * n3) // 100
    return render(req, 'result.html', {'resultData': res})