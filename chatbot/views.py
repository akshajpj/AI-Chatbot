
import openai
from django.shortcuts import render
api_key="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"
openai.api_key = api_key


# Create your views here.
from django.shortcuts import render
from .models import Chatbot
from django.db.models import Max
import openai


def chatbot(request):

    if request.method == "POST":
        chat = request.POST.get('Chatbot')

        if chat:
            res = chat_with_gpt(chat)

            # Get last chatbot_id
            last = Chatbot.objects.aggregate(Max('chatbot_id'))['chatbot_id__max']

            if last is None:
                new_id = 1
            else:
                new_id = last + 1

            # Save chat
            Chatbot.objects.create(
                chatbot_id=new_id,
                message=chat,
                reply=res
            )

    chats = Chatbot.objects.all().order_by('chatbot_id')

    return render(request, 'chatbot/Chatbot.html', {'chats': chats})


def chat_with_gpt(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=2000,
            temperature=0.7,
        )

        return response['choices'][0]['message']['content'].strip()

    except Exception as e:
        return str(e)