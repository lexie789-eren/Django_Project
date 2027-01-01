from django.shortcuts import redirect
from django.http import HttpResponse


def unauthenticated(view_fu):
    def wrap(request,*args, **kwargs):
        if request.user.is_authenticated:
            if request.user.groups.filter(name='userr').exists():
                return redirect("homepage")
            else:
                return redirect("dashboard")
        else:
            return view_fu(request,*args, **kwargs)
    return wrap


def admin_only(view_fu):
    def wrapp(request,*args, **kwargs):
        if request.user.groups.filter(name='admin').exists():
            return view_fu(request,*args, **kwargs)
        if request.user.groups.filter(name='user').exists():
            return redirect("home_log")
        return HttpResponse("user is not allow")
    return wrapp

def check_role(allow_role=[]):
    def role(view_fu):
        def wrap(request,*args, **kwargs):
            role = None

            if request.user.groups.exists():
                role = request.user.groups.all()[0].name

            if role in allow_role:
                return view_fu(request,*args, **kwargs)
            else:
                return HttpResponse("U are not allow")
        return wrap
    return role
            

        
