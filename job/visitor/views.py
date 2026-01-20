from django.shortcuts import render

def form_page(request):
    return render(request, 'login.html')

def result_page(request):
    data = request.GET
    username = data.get('username')
    return render(request, 'main.html', {
        'username': username,
        'data': data
    })
