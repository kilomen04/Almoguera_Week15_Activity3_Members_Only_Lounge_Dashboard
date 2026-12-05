from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST


def login_view(request):
    error = None
    if request.method == 'POST':
        uname = request.POST.get('username', '')
        pwd = request.POST.get('password', '')
        # authenticate() only checks the credentials; it returns a User or None
        user = authenticate(request, username=uname, password=pwd)
        if user is not None:
            login(request, user)  # starts the session
            return redirect(settings.LOGIN_REDIRECT_URL)
        error = 'Invalid username or password.'
    return render(request, 'login.html', {'error': error})


@never_cache      # stops the browser from saving a copy of this private page
@login_required   # signed-out visitors are redirected to the login page
def dashboard(request):
    return render(request, 'dashboard.html')


@require_POST     # logout only through the form button, not by visiting a link
def logout_view(request):
    logout(request)  # ends the session
    return redirect('login')
