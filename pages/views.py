from django.shortcuts import render
from .forms import ContactForm
from django.core.mail import send_mail
from projects.models import Skill

# Create your views here (either thru functions or classes)
def home_view(request):
    return render(request, 'pages/home.html')

def about_me_view(request):
    skills_list = Skill.objects.all()
    context= {"skills":skills_list}
    return render(request, 'pages/about_me.html', context)

def experience_view(request):
    skills_list = Skill.objects.all()
    context= {"skills":skills_list}
    return render(request, 'pages/experience.html', context)

def contact_view(request):
    # means that the user has submitted the form and not empty
    if request.method == 'POST': #means the form is not empty
        #to send the email
        form = ContactForm(request.POST)
        #collect the data from the form and send an email
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            #Build the full email content
            message_body = (
                f'You have a new email from your portfolio \n\n'
                f'Name: {name}\n'
                f'Email: {email}\n\n'
                f'Message: {message}'
            )
            # try send the email
            try:
                #Send the email using Django's send_mail function
                send_mail(
                   "Email from Portfolio Contact Form", # Subject
                    message_body, # message body --> the user typed
                    email, # From email: The user's email
                    ['surgthepro@gmail.com'] # TO: Where you want to receive the email
                )
                #after sending the email, you can redirect to a success page or render a success message
                form = ContactForm() # Reset the form after successful submission
                return render(request, 'pages/contact.html', {'form': form})
            except Exception as e:
                print(f'Error sending email: {e}')
                return render(request, 'pages/contact.html', {'form': form})
                   
        else:
            print("Form is not valid.")
            return render(request, 'pages/contact.html', {'form': form})
    
    else:
        form = ContactForm()
        return render(request, 'pages/contact.html', {'form': form})
       
    

