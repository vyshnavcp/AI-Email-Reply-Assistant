from myapp.models import EmailHistory
from django.shortcuts import render
from datetime import datetime
from django.shortcuts import redirect, render
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from myapp.models import * 
from django.contrib.auth.models import User,Group
from django.contrib.auth import authenticate,login
from myapp.models import *
from .ollama_helper import generate_reply

# Create your views here.

def home(request):

    generated_reply = ""

    if request.method == "POST":

        email_text = request.POST.get("email")
        tone = request.POST.get("tone")

        generated_reply = generate_reply(
            email_text,
            tone
        )

        EmailHistory.objects.create(
            customer_email=email_text,
            generated_reply=generated_reply,
            tone=tone
        )

    return render(
        request,
        "home.html",
        {
            "generated_reply": generated_reply
        }
    )

def history(request):

    emails = EmailHistory.objects.order_by(
        "-created_at"
    )

    return render(
        request,
        "history.html",
        {
            "emails": emails
        }
    )


    
    