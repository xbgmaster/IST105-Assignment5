from django.shortcuts import render
from .forms import InputForm
import math
import random
import requests


def puzzle(request):
    error = None
    number_result = None
    binary_text = None
    vowel_count = None
    treasure_result = None

    if request.method == "POST":
        form = InputForm(request.POST)
        if form.is_valid():
            number = form.cleaned_data['number']
            text = form.cleaned_data['text']

            number_result = number_puzzle(number)
            binary_text, vowel_count = text_puzzle(text)
            treasure_result = treasure_hunt()  
        else:
            error = "Invalid input."         
           
    else:
        form = InputForm()

    return render(request, "result.html", {
        "form": form,
        "number_result": number_result,
        "binary_text": binary_text,
        "vowel_count": vowel_count,
        "treasure_result": treasure_result,
        "error": error,
        "client_ip": get_instance_public_ip()
    })

def get_instance_public_ip():
    try:
        response = requests.get("http://checkip.amazonaws.com", timeout=2)
        if response.status_code == 200:
            return response.text.strip()
    except requests.RequestException:
        return "IP no disponible"



def number_puzzle(number):
    if number % 2 == 0:
        result = f"- The number is even. Its square root is {math.sqrt(number):.2f}."
    else:
        result = f"- The number is odd. Its cube is {number ** 3}."
    return result

# convert text to binary and count vowels
def text_puzzle(text):
    binary_text = ''.join(format(ord(c), '08b') for c in text)
    vowels = "aeiouAEIOU"
    vowel_count = sum(1 for char in text if char in vowels)
    return binary_text, vowel_count

# Function to simulate the treasure hunt
def treasure_hunt():
    target_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 5
    attemptNumber = "" 
    while attempts < max_attempts:
        # Simulate a guess
        guess = random.randint(1, 100)
        attempts += 1
        attemptNumber += f"- Attempt {attempts}: {guess} \n"

        if guess == target_number:
            return f"The secret number is {target_number} \n{attemptNumber}You found the treasure in {attempts} attempts!"
    return f"Sorry :( ! You couldn't guess the number {target_number} within {max_attempts} attempts. Try again!"

