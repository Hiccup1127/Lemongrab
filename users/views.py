from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import SignupForm


def signup_view(request):
	template_name = "users/signup.html"
	form = SignupForm(data=request.POST or None)

	if request.method=="POST":
		if form.is_valid():
			form.save()
			return redirect("index")

	context = {
		"form": form,
	}
	return render(request, template_name, context=context)

def login_view(request):
	template_name = "users/login.html"
	form = AuthenticationForm(request, data=request.POST or None)

	if request.method=="POST":
		if form.is_valid():
			user = form.get_user()
			login(request, user)
			return redirect("index")

	context = {
		"form": form,
	}
	return render(request, template_name, context=context)

@login_required
def logout_view(request):
	if request.method!="POST":
		messages.error(request, "Oops. Something is wrong.")
		return redirect("index")

	logout(request)
	return redirect("index")

def profile_view(request, user_url):
	template_name = "users/profile.html"

	context = {}
	return render(request, template_name, context)