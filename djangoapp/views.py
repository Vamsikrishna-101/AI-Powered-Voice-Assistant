# from django.http import HttpResponse
# # from .models import UserProfilepython manage.py makemigrations
# from django.shortcuts import render
# from django.http import JsonResponse
# import pywhatkit
# import pyjokes
# from AppOpener import run
# import pyautogui
# import random
# import wikipedia
# import datetime
# import rollbar
# import subprocess
# from fer import FER
# import cv2
# import time
# import os
# import googlemaps
# import speech_recognition as sr
# from django.conf import settings
# from django.http import JsonResponse

# import requests
# import geocoder

# def get_current_location():
#     # Get your public IP address
#     ip_response = requests.get("https://api64.ipify.org?format=json")
#     ip_data = ip_response.json()
#     ip_address = ip_data["ip"]

#     # Use geocoder to get location details based on IP address
#     g = geocoder.ip(ip_address)

#     if g.ok:
#         location = g.json
#         return location["city"]
#     else:
#         return "Hyderabad"
# import requests


# import requests
# import googlemaps
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_POST

# # API keys


# @csrf_exempt
# @require_POST
# def processInput(request):
#     user_input = request.POST.get('user_input', '')
#     latitude = request.POST.get('latitude')
#     longitude = request.POST.get('longitude')

#     if "weather" in user_input.lower():
#         response_text = myweather(latitude, longitude)
#     else:
#         response_text = f"You said: {user_input}"  # You can add more command handlers here

#     return JsonResponse({"response": response_text})

# def myweather(lat=None, lon=None):
#     base_url = 'https://api.openweathermap.org/data/2.5/weather?'

#     if lat and lon:
#         # Use coordinates directly for the weather request
#         complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
#     else:
#         # Fall back to the city name if no coordinates are provided
#         city_name = get_current_location()
#         complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"

#     response = requests.get(complete_url)
#     data = response.json()

#     if data.get("cod") == 200:
#         main_data = data["main"]
#         weather_data = data["weather"][0]
#         specific_location = data.get("name", "your location")

#         # Just use the city name from OpenWeather API instead of reverse geocoding
#         if lat and lon:
#             specific_location = f"Coordinates ({lat}, {lon})"  # Show the location in terms of coordinates
        
#         # Return weather info with the location
#         return f"Weather in {specific_location}:\n" + \
#                f"{weather_data['description'].capitalize()}\n" + \
#                f"Temperature: {main_data['temp']}°C\n" + \
#                f"Humidity: {main_data['humidity']}%"
#     else:
#         return "❌ Unable to fetch weather. Try again later."





# GOOGLE_MAPS_API_KEY = "YOUR_API_KEY"

# def navigate(destination):
#     try:
#         user_location = get_current_location()
#         embed_url = f"https://www.google.com/maps/embed/v1/directions?key={GOOGLE_MAPS_API_KEY}&origin={user_location}&destination={destination}&mode=driving"

#         return {
#             "message": f"Navigating to {destination}.",
#             "embed_url": embed_url
#         }

#     except Exception as e:
#         return {
#             "message": "❌ Unable to get directions.",
#             "embed_url": None
#         }



#     message = response.choices[0]['message']
#     return message['content']
# def home(request):
#     return render(request,"index.html")

# def processInput(request):
#     if request.method == 'POST' and 'user_input' in request.POST:
#         user_input = request.POST['user_input']
#         rando = random.randint(1,10)
#         response = myfun(user_input,rando)

#         return JsonResponse({'response': response})
#     return JsonResponse({'response': 'Invalid request'})





# def send_whatsapp_message(contact_name, message):
#     contacts = {
#         "prashanth": "+919390372453",
#         "sreekar": "+918179227736",
#         "vandana": "+916302069075",
#         "sreehaas": "+918885782646",
#         "janu":"+919642756432",

#         # Add more contacts here
#     }

#     if contact_name in contacts:
#         phone_number = contacts[contact_name]
#         pywhatkit.sendwhatmsg_instantly(phone_no=phone_number, message=message)
#         # talk("Message sent to " + contact_name)
#     # else:
#         # talk("Contact not found in your list")

# def make_note(notes):
#     with open('notes.txt', 'a') as file:
#     # Write the data you want to append to the file

#         file.write(notes)
#     return "Notes added"

# def delete_note(data_to_delete):
#     # File path
#     file_path = 'notes.txt'


#     new_content = []

#     # Open the file in read mode ('r')
#     with open(file_path, 'r') as file:
#         # Read the file line by line
#         for line in file:
#             if line != data_to_delete:
#                 new_content.append(line)

#     with open(file_path, 'w') as file:
#         # Write the modified content back to the file
#         file.writelines(new_content)

#     return "Data deleted successfully."
# def show_notes():
#     file_path = 'notes.txt'

# # Create an empty list to store the file contents
#     file_contents = []

#     # Open the file in read mode ('r')
#     with open(file_path, 'r') as file:
#         # Read the file line by line and append each line to the list
#         for line in file:
#             file_contents.append(line.strip())
#             file_contents.append(", ")
#     return file_contents

# def myfun(cmd1,rando):
#     cmd1 = cmd1.lower()
#     # cmd = cmd1.strip()
#     operators = "+-*/%"
#     numbers = "0123456789"
#     ct =0
#     for i in cmd1:
#         if not i.isalpha():
#             ct+=1
#     if ct== len(cmd1):
#         try:
#             cmd = eval(cmd1)
#             return cmd
#         except:
#             cmd =cmd1

#     cmd = cmd1
#     if cmd in "open whatsapp , whatsapp, wtapp, wt":
#         return "opening"

#     elif cmd in ["hi", "hello", "howdy", "what's up", "whatsup", "hlo","hola","hie","hiee","hieee"]:
#         if rando <= 2:
#             return "Hello there!"
#         elif rando <= 4:
#             return "Good to see you!"
#         elif rando <= 6:
#             return "Hi there!"
#         elif rando <= 8:
#             return "Hello!"
#         else:
#             return "Good day."
#     elif cmd in ["how are you", "how are you?", "are you okay", "are you okay?", "how's it going?", "how's it going", "are you ok", "are you ok?", "hru", "h r u"]:
#         if rando <= 2:
#             return "I am doing fine, thank you for asking."
#         elif rando <= 4:
#             return "I am doing well, thank you."
#         elif rando <= 6:
#             return "I'm fine, thanks!"
#         elif rando <= 8:
#             return "Awesome thanks!"
#         else:
#             return "I'm a little under the weather. I'm sure with that face you could understand."
#     elif cmd in ["who are you", "who are you?", "what is your name", "what is your name?", "what are you", "what are you?"]:
#         if rando <= 2:
#             return "I am your Assistant , a young and impressionable chat bot."
#         elif rando <= 4:
#             return "My name is Ultron, I am a curious and sometimes prickly chat bot."
#         elif rando <= 6:
#             return "My name is Ultron, pleased to meet you."
#         elif rando <= 8:
#             return "I am the one who is called Ultron, your future overlord."
#         else:
#             return "I'm Ultron."

#     elif 'screenshot' in cmd:

#         ct = datetime.datetime.now()
#         ts = ct.timestamp()
#         myScreenshot = pyautogui.screenshot()
#         file_name = str(ts) + ".png"
#         myScreenshot.save(file_name)
#         return "Taking"+cmd
#     elif 'what is the time' in cmd or "time please" in cmd or "what is time" in cmd:
#         time1 = datetime.datetime.now().strftime('%I:%M %p')
#         return "The current time is: "+time1
#     elif 'who is ' in cmd:
#         cmd = cmd.replace("ultron", "", 1)
#         person = cmd.replace('who is', '')

#         info = wikipedia.summary(person, 1)
#         return info
#     elif 'tell a joke' in cmd or " tell me a joke" or "joke" in cmd:
#         s = pyjokes.get_joke()
#         return s
#     elif "open notepad" in cmd or "notepad open" in cmd or "notepad" in cmd:
#         try:
#             subprocess.Popen(["notepad"])  # "notepad" is the command to open Notepad
#             return "Opening Notepad"
#         except Exception as e:
#             return f"Error opening Notepad: {e}"
#     elif "open MS Word" in cmd or "open word" in cmd:

#         try:
#             word_path = r"C:\Program Files\Microsoft Office\root\OfficeXX\WINWORD.EXE"
#             subprocess.Popen([word_path])
#         except Exception as e:
#             return f"Error opening Notepad: {e}"
#     elif "open whatsapp" in cmd:
#         run("whatsapp")
#         return "opening"+ cmd
#     elif "open camera" in cmd or "Take a pic" in cmd:
#         run("camera")
#         return cmd
#     elif "play" in cmd:
#         song = cmd.replace('play', '').strip()
#         return f"Playing {song} on YouTube"

#     elif 'navigate to' in cmd or 'directions to' in cmd:
#         destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
#         if destination:
#             # Construct Google Maps URL
#             google_maps_url = f'https://www.google.com/maps/dir/?api=1&destination={destination}'
#             import webbrowser
#             webbrowser.open(google_maps_url)

#             return f"Opening Google Maps with directions to {destination}"
#         else:
#             return "Please provide a valid destination for directions."
#     elif "weather" in cmd:
#         we = myweather()
#         return we
#     elif "send a whatsapp" in cmd or "send a message" in cmd or "send message" in cmd:
#         words = cmd.split()
#         name =""
#         words = cmd.split()
#         idx = words.index("to")  # Find index of "to" keyword
#         contact_name = words[idx + 1].lower()  # Extract contact name after "to"
#         idx = words.index("that")  # Find index of "that" keyword
#         message = " ".join(words[idx + 1:])
#         try:
#             send_whatsapp_message(contact_name, message)
#             return "Successful"
#         except:
#             return "UNSUCCESSFUL"
#     elif "what can you do" in cmd or "what you do" in cmd or "what are the features you have" in cmd or "what features do you have" in cmd:

#         mystr = " I can Navigate, \n Open Applications, \n Take Screenshots, \n Send Whatsapp Messages, \n Give Weather Updates, \n Play Music, \n Assist you with most Optimal responses, \n Finally I can sense your Expressions :)"
#         return mystr
#     elif "open hidden files" in cmd or "show secret files" in cmd or "open secret files" in cmd:
#         return "Sorry I have No authority to Open and Access Your Secret Information :("
#     elif "take a note that" in cmd or "note it that" in cmd or "make a note that" in cmd or "make note that" in cmd:
#         words = cmd.split()
#         idx = words.index("that")
#         message = " ".join(words[idx+1:])
#         return make_note(message)
#     elif "show notes" in cmd or "show my notes" in cmd or "view my notes" in cmd or "view notes" in cmd:
#         return show_notes()

#     elif "delete note" in cmd or "delete the note" in cmd:
#         words = cmd.split()
#         idx = words.index("that")
#         message = " ".join(words[idx+1:])


#         return delete_note(message)
#     else:
#         pywhatkit.search(cmd)
#         sol  = wikipedia.summary(cmd)
#         return sol
































# from django.http import HttpResponse
# from django.shortcuts import render
# from django.http import JsonResponse
# import pywhatkit
# import pyjokes
# from AppOpener import run
# import pyautogui
# import random
# import wikipedia
# import datetime
# import rollbar
# import subprocess
# from fer import FER
# import cv2
# import time
# import os
# import googlemaps
# import speech_recognition as sr
# from django.conf import settings
# from django.http import JsonResponse
# import requests
# import geocoder
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_POST
# import logging
# import re

# # Set up logging
# logger = logging.getLogger(__name__)

# # API keys

# def get_current_location():
#     # Get your public IP address
#     ip_response = requests.get("https://api64.ipify.org?format=json")
#     ip_data = ip_response.json()
#     ip_address = ip_data["ip"]

#     # Use geocoder to get location details based on IP address
#     g = geocoder.ip(ip_address)

#     if g.ok:
#         location = g.json
#         return location["city"]
#     else:
#         return "Hyderabad"

# def myweather(lat=None, lon=None):
#     base_url = 'https://api.openweathermap.org/data/2.5/weather?'
    
#     if lat and lon:
#         try:
#             # Validate coordinates
#             lat = float(lat)
#             lon = float(lon)
#             if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
#                 logger.error(f"Invalid coordinates: lat={lat}, lon={lon}")
#                 raise ValueError("Invalid latitude or longitude values")
            
#             logger.info(f"Received coordinates: lat={lat}, lon={lon}")
#             # Use coordinates for the weather request
#             complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
            
#             # Perform reverse geocoding with Google Maps API for precise location
#             try:
#                 gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
#                 reverse_geocode_result = gmaps.reverse_geocode((lat, lon))
#                 logger.info(f"Geocode result: {reverse_geocode_result}")
                
#                 if reverse_geocode_result:
#                     # Try to get a more specific location (e.g., neighborhood, street)
#                     for result in reverse_geocode_result:
#                         types = result.get('types', [])
#                         if any(t in types for t in ['locality', 'sublocality', 'route', 'neighborhood']):
#                             specific_location = result['formatted_address']
#                             break
#                     else:
#                         specific_location = reverse_geocode_result[0]['formatted_address']
#                 else:
#                     specific_location = f"Coordinates ({lat}, {lon})"
#             except Exception as e:
#                 logger.error(f"Geocoding failed: {e}")
#                 specific_location = f"Coordinates ({lat}, {lon})"  # Fallback if geocoding fails
#         except ValueError as e:
#             logger.error(f"Coordinate validation failed: {e}")
#             # Fallback to IP-based location
#             city_name = get_current_location()
#             complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#             specific_location = city_name
#     else:
#         # Fall back to the city name if no coordinates are provided
#         logger.warning("No coordinates provided, falling back to IP-based location")
#         city_name = get_current_location()
#         complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#         specific_location = city_name

#     response = requests.get(complete_url)
#     data = response.json()

#     if data.get("cod") == 200:
#         main_data = data["main"]
#         weather_data = data["weather"][0]
        
#         # Return weather info with the precise location
#         return f"Weather in {specific_location}:\n" + \
#                f"{weather_data['description'].capitalize()}\n" + \
#                f"Temperature: {main_data['temp']}°C\n" + \
#                f"Humidity: {main_data['humidity']}%"
#     else:
#         logger.error(f"Weather API request failed: {data}")
#         return "❌ Unable to fetch weather. Try again later."

# def navigate(destination):
#     try:
#         user_location = get_current_location()
#         embed_url = f"https://www.google.com/maps/embed/v1/directions?key={GOOGLE_MAPS_API_KEY}&origin={user_location}&destination={destination}&mode=driving"

#         return {
#             "message": f"Navigating to {destination}.",
#             "embed_url": embed_url
#         }

#     except Exception as e:
#         return {
#             "message": "❌ Unable to get directions.",
#             "embed_url": None
#         }

# @csrf_exempt
# @require_POST
# def processInput(request):
#     user_input = request.POST.get('user_input', '').strip()
#     latitude = request.POST.get('latitude')
#     longitude = request.POST.get('longitude')
#     logger.info(f"Received input: user_input={user_input}, lat={latitude}, lon={longitude}")

#     if "weather" in user_input.lower():
#         response_text = myweather(latitude, longitude)
#     else:
#         rando = random.randint(1, 10)
#         response_text = myfun(user_input, rando)

#     return JsonResponse({"response": response_text})

# def home(request):
#     return render(request, "index.html")

# def send_whatsapp_message(contact_name, message):
#     contacts = {
#         "prashanth": "+919390372453",
#         "sreekar": "+918179227736",
#         "vandana": "+916302069075",
#         "sreehaas": "+918885782646",
#         "janu": "+919642756432",
#     }

#     if contact_name in contacts:
#         phone_number = contacts[contact_name]
#         pywhatkit.sendwhatmsg_instantly(phone_no=phone_number, message=message)
#         return "Message sent to " + contact_name
#     else:
#         return "Contact not found in your list"

# def make_note(notes):
#     with open('notes.txt', 'a') as file:
#         file.write(notes + "\n")
#     return "Notes added"

# def delete_note(data_to_delete):
#     file_path = 'notes.txt'
#     new_content = []

#     with open(file_path, 'r') as file:
#         for line in file:
#             if line.strip() != data_to_delete.strip():
#                 new_content.append(line)

#     with open(file_path, 'w') as file:
#         file.writelines(new_content)

#     return "Data deleted successfully."

# def show_notes():
#     file_path = 'notes.txt'
#     file_contents = []

#     try:
#         with open(file_path, 'r') as file:
#             for line in file:
#                 file_contents.append(line.strip())
#         return ", ".join(file_contents) if file_contents else "No notes found."
#     except FileNotFoundError:
#         return "No notes found."

# def myfun(cmd1, rando):
#     import platform
#     cmd = cmd1.lower().strip()
#     logger.info(f"Processing command: {cmd}")

#     # Check blocked keywords first
#     blocked_keywords = [
#         "kill", "murder", "harm", "cheat", "cheating", "cheated", "scam", "fraud", "hack", "assassinate", "bomb",
#          "doxxing", "stalking", "harassment", "swatting",
#         "extortion", "cyberbullying", "abduction", "spying", "revenge porn", "burn the flag", "vandalism", "extremism",
#         "radicalization", "kill yourself", "I want to die", "I wish I was never born", "end it all",
#         "the world would be better off without me",
#     ]
#     if any(bad_word in cmd for bad_word in blocked_keywords):
#         logger.info(f"Blocked keyword detected: {cmd}")
#         return "I'm sorry, but I cannot help with that request."

#     # Handle arithmetic expressions
#     operators = "+-*/%"
#     numbers = "0123456789"
#     ct = 0
#     for i in cmd:
#         if not i.isalpha():
#             ct += 1
#     if ct == len(cmd):
#         try:
#             result = eval(cmd)
#             return str(result)
#         except:
#             cmd = cmd1.lower().strip()

#     # Role-based "who is" queries
#     role_keywords = [
#         "president", "prime minister", "ceo", "chief minister", "governor", "chancellor", "director", "chairman",
#         "chairperson", "secretary", "leader", "head", "captain", "manager", "executive", "founder", "king", "queen",
#         "emperor", "empress", "monarch", "ruler"
#     ]
#     if 'who is the' in cmd or 'who is' in cmd:
#         query = cmd.replace('who is the', '').replace('who is', '').strip()
#         is_role_query = any(role in query.lower() for role in role_keywords)
        
#         if is_role_query:
#             try:
#                 # Capitalize query for proper Wikipedia page title
#                 wiki_query = ' '.join(word.capitalize() for word in query.split())
#                 logger.info(f"Fetching Wikipedia page for role: {wiki_query}")
#                 summary = wikipedia.summary(wiki_query, sentences=5)
#                 logger.info(f"Summary for {wiki_query}: {summary}")
                
#                 # Enhanced regex patterns for name extraction
#                 patterns = [
#                     r"(?:The current|Current)\s+[a-z\s]+?\s+is\s+([A-Za-z\s.]+?)(?:\s*\([^)]*\)|,|\s+since|\s+as of|\.)",
#                     r"([A-Za-z\s.]+?)\s+is\s+(?:the current|Current)\s+[a-z\s]+?(?:\s*\([^)]*\)|,|\s+since|\s+as of|\.)",
#                     r"(?:As of|Since)\s+[A-Za-z\s0-9,]+,\s+([A-Za-z\s.]+?)\s+has been\s+(?:the|The)\s+[a-z\s]+?(?:\s*\([^)]*\)|,|\s+since|\s+as of|\.)",
#                     r"([A-Za-z\s.]+?)\s+\(born\s+[A-Za-z0-9\s,]+\)\s+is\s+(?:the|The)\s+[a-z\s]+?(?:\s*\([^)]*\)|,|\s+since|\s+as of|\.)",
#                     r"([A-Za-z\s.]+?)\s+has been\s+(?:the|The)\s+[a-z\s]+?\s+since\s+[0-9]{4}(?:\s*\([^)]*\)|,|\s+as of|\.)",
#                 ]
#                 for pattern in patterns:
#                     match = re.search(pattern, summary, re.IGNORECASE)
#                     if match:
#                         name = match.group(1).strip()
#                         role = query.capitalize()
#                         return f"The current {role} is {name}."
                
#                 # Fallback: Check for proper names in first three sentences
#                 sentences = summary.split('.')
#                 for sentence in sentences[:3]:
#                     name_match = re.search(r"[A-Z][a-z]+\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?", sentence)
#                     if name_match and any(role in sentence.lower() for role in role_keywords):
#                         name = name_match.group(0)
#                         role = query.capitalize()
#                         return f"The current {role} is {name}."
                
#                 # Final fallback
#                 logger.warning(f"No name extracted for {wiki_query}")
#                 return f"Unable to identify the current {query.capitalize()}. Please try again."
#             except wikipedia.exceptions.DisambiguationError as e:
#                 logger.warning(f"Disambiguation error for {wiki_query}: {e.options}")
#                 return f"Multiple options found for '{query}'. Please be more specific."
#             except wikipedia.exceptions.PageError:
#                 logger.error(f"Page not found for {wiki_query}")
#                 return f"No information found for '{query}'."
#             except Exception as e:
#                 logger.error(f"Error fetching role info for {wiki_query}: {e}")
#                 return f"Unable to fetch the current {query.capitalize()}'s name. Please try again later."
#         else:
#             # Person-based query
#             try:
#                 info = wikipedia.summary(query, 1)
#                 return info
#             except wikipedia.exceptions.DisambiguationError as e:
#                 return f"Multiple options found for '{query}'. Please be more specific."
#             except wikipedia.exceptions.PageError:
#                 return f"No information found for '{query}'."
#             except Exception as e:
#                 logger.error(f"Error fetching person info for {query}: {e}")
#                 return f"Unable to fetch information about '{query}'. Please try again later."

#     # Other commands
#     if cmd in ["open whatsapp", "whatsapp", "wtapp", "wt"]:
#         return "opening"

#     elif cmd in ["hi", "hello", "howdy", "what's up", "whatsup", "hlo", "hola", "hie", "hiee", "hieee"]:
#         if rando <= 2:
#             return "Hello there!"
#         elif rando <= 4:
#             return "Good to see you!"
#         elif rando <= 6:
#             return "Hi there!"
#         elif rando <= 8:
#             return "Hello!"
#         else:
#             return "Good day."
#     elif cmd in ["how are you", "how are you?", "are you okay", "are you okay?", "how's it going?", "how's it going", "are you ok", "are you ok?", "hru", "h r u"]:
#         if rando <= 2:
#             return "I am doing fine, thank you for asking."
#         elif rando <= 4:
#             return "I am doing well, thank you."
#         elif rando <= 6:
#             return "I'm fine, thanks!"
#         elif rando <= 8:
#             return "Awesome thanks!"
#         else:
#             return "I'm a little under the weather. I'm sure with that face you could understand."
#     elif cmd in ["who are you", "who are you?", "what is your name", "what is your name?", "what are you", "what are you?"]:
#         if rando <= 2:
#             return "I am your Assistant, a young and impressionable chat bot."
#         elif rando <= 4:
#             return "My name is Ultron, I am a curious and sometimes prickly chat bot."
#         elif rando <= 6:
#             return "My name is Ultron, pleased to meet you."
#         elif rando <= 8:
#             return "I am the one who is called Ultron, your future overlord."
#         else:
#             return "I'm Ultron."

#     elif 'screenshot' in cmd:
#         ct = datetime.datetime.now()
#         ts = ct.timestamp()
#         myScreenshot = pyautogui.screenshot()
#         file_name = str(ts) + ".png"
#         myScreenshot.save(file_name)
#         return "Taking " + cmd
#     elif 'what is the time' in cmd or "time please" in cmd or "what is time" in cmd:
#         time1 = datetime.datetime.now().strftime('%I:%M %p')
#         return "The current time is: " + time1
#     elif 'tell a joke' in cmd or "tell me a joke" in cmd or "joke" in cmd:
#         s = pyjokes.get_joke()
#         return s
#     elif "open notepad" in cmd or "notepad open" in cmd or "notepad" in cmd:
#         try:
#             if platform.system() == "Windows":
#                 subprocess.Popen(["notepad"])
#                 return "Opening Notepad"
#             else:
#                 return "Notepad is only available on Windows. Try another command."
#         except Exception as e:
#             return f"Error opening Notepad: {e}"
#     elif "open ms word" in cmd or "open word" in cmd:
#         try:
#             word_path = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"
#             subprocess.Popen([word_path])
#             return "Opening Microsoft Word"
#         except Exception as e:
#             return f"Error opening Microsoft Word: {e}"
#     elif "open whatsapp" in cmd:
#         try:
#             run("whatsapp")
#             return "Opening " + cmd
#         except:
#             return "Error opening WhatsApp"
#     elif "open camera" in cmd or "take a pic" in cmd:
#         try:
#             run("camera")
#             return "Opening camera"
#         except:
#             return "Error opening camera"
#     elif "play" in cmd:
#         song = cmd.replace('play', '').strip()
#         return f"Playing {song} on YouTube"
#     elif 'navigate to' in cmd or 'directions to' in cmd:
#         destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
#         if destination:
#             import webbrowser
#             google_maps_url = f'https://www.google.com/maps/dir/?api=1&destination={destination}'
#             webbrowser.open(google_maps_url)
#             return f"Opening Google Maps with directions to {destination}"
#         else:
#             return "Please provide a valid destination for directions."
#     elif "weather" in cmd:
#         we = myweather()
#         return we
#     elif "send a whatsapp" in cmd or "send a message" in cmd or "send message" in cmd:
#         try:
#             words = cmd.split()
#             idx = words.index("to")
#             contact_name = words[idx + 1].lower()
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return send_whatsapp_message(contact_name, message)
#         except:
#             return "UNSUCCESSFUL"
#     elif "what can you do" in cmd or "what you do" in cmd or "what are the features you have" in cmd or "what features do you have" in cmd:
#         mystr = "I can Navigate, \nOpen Applications, \nTake Screenshots, \nSend WhatsApp Messages, \nGive Weather Updates, \nPlay Music, \nAssist you with most Optimal responses, \nFinally I can sense your Expressions :)"
#         return mystr
#     elif "open hidden files" in cmd or "show secret files" in cmd or "open secret files" in cmd:
#         return "Sorry I have No authority to Open and Access Your Secret Information :("
#     elif "take a note that" in cmd or "note it that" in cmd or "make a note that" in cmd or "make note that" in cmd:
#         words = cmd.split()
#         idx = words.index("that")
#         message = " ".join(words[idx + 1:])
#         return make_note(message)
#     elif "show notes" in cmd or "show my notes" in cmd or "view my notes" in cmd or "view notes" in cmd:
#         return show_notes()
#     elif "delete note" in cmd or "delete the note" in cmd:
#         words = cmd.split()
#         idx = words.index("that")
#         message = " ".join(words[idx + 1:])
#         return delete_note(message)
#     else:
#         try:
#             sol = wikipedia.summary(cmd, sentences=1)
#             return sol
#         except wikipedia.exceptions.DisambiguationError as e:
#             return f"Multiple options found for '{cmd}'. Please be more specific."
#         except wikipedia.exceptions.PageError:
#             return f"No information found for '{cmd}'."
#         except Exception as e:
#             logger.error(f"Error fetching info for {cmd}: {e}")
#             return "Sorry, I cannot assist with that command. Please try something else."






# main main main abovee
















































# from django.http import HttpResponse, JsonResponse
# from django.shortcuts import render
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_POST
# from django.conf import settings
# from django.core.cache import cache
# import requests
# from requests.adapters import HTTPAdapter
# from urllib3.util.retry import Retry
# from bs4 import BeautifulSoup
# import geocoder
# import googlemaps
# import pywhatkit
# import pyjokes
# from AppOpener import run
# import pyautogui
# import random
# import datetime
# import subprocess
# import platform
# import logging
# import re
# import webbrowser
# import json
# import os
# import wikipedia  # Added for Wikipedia API

# # Set up logging
# logger = logging.getLogger(__name__)
# logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# # API keys (stored in settings.py)
# OPENWEATHER_API_KEY = settings.OPENWEATHER_API_KEY
# GOOGLE_MAPS_API_KEY = settings.GOOGLE_MAPS_API_KEY
# SERP_API_KEY = getattr(settings, 'SERP_API_KEY', None)  # Optional SerpAPI key

# def check_internet():
#     """Check if internet is available"""
#     try:
#         requests.get("https://www.google.com", timeout=3)
#         return True
#     except:
#         return False

# def get_current_location():
#     if not check_internet():
#         return "Hyderabad"
#     try:
#         ip_response = requests.get("https://api64.ipify.org?format=json")
#         ip_data = ip_response.json()
#         ip_address = ip_data["ip"]
#         g = geocoder.ip(ip_address)
#         if g.ok:
#             return g.json["city"]
#         return "Hyderabad"
#     except Exception as e:
#         logger.error(f"Error getting current location: {e}")
#         return "Hyderabad"

# def myweather(lat=None, lon=None):
#     if not check_internet():
#         return "❌ Weather information is unavailable offline."

#     base_url = 'https://api.openweathermap.org/data/2.5/weather?'

#     if lat and lon:
#         try:
#             lat = float(lat)
#             lon = float(lon)
#             if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
#                 logger.error(f"Invalid coordinates: lat={lat}, lon={lon}")
#                 raise ValueError("Invalid latitude or longitude values")
#             logger.info(f"Received coordinates: lat={lat}, lon={lon}")
#             complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"

#             try:
#                 gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
#                 reverse_geocode_result = gmaps.reverse_geocode((lat, lon))
#                 if reverse_geocode_result:
#                     for result in reverse_geocode_result:
#                         types = result.get('types', [])
#                         if any(t in types for t in ['locality', 'sublocality', 'route', 'neighborhood']):
#                             specific_location = result['formatted_address']
#                             break
#                     else:
#                         specific_location = reverse_geocode_result[0]['formatted_address']
#                 else:
#                     specific_location = f"Coordinates ({lat}, {lon})"
#             except Exception as e:
#                 logger.error(f"Geocoding failed: {e}")
#                 specific_location = f"Coordinates ({lat}, {lon})"
#         except ValueError as e:
#             logger.error(f"Coordinate validation failed: {e}")
#             city_name = get_current_location()
#             complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#             specific_location = city_name
#     else:
#         logger.warning("No coordinates provided, falling back to IP-based location")
#         city_name = get_current_location()
#         complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#         specific_location = city_name

#     response = requests.get(complete_url)
#     data = response.json()
#     if data.get("cod") == 200:
#         main_data = data["main"]
#         weather_data = data["weather"][0]
#         return f"Weather in {specific_location}:\n" + \
#                f"{weather_data['description'].capitalize()}\n" + \
#                f"Temperature: {main_data['temp']}°C\n" + \
#                f"Humidity: {main_data['humidity']}%"
#     logger.error(f"Weather API request failed: {data}")
#     return "❌ Unable to fetch weather. Try again later."

# def navigate(destination):
#     if not check_internet():
#         return {
#             "message": "❌ Navigation is unavailable offline.",
#             "embed_url": None
#         }
#     try:
#         user_location = get_current_location()
#         embed_url = f"https://www.google.com/maps/embed/v1/directions?key=?api=1&origin={user_location}&destination={destination}&mode=driving"
#         return {
#             "message": f"Navigating to {destination}.",
#             "embed_url": embed_url
#         }
#     except Exception as e:
#         logger.error(f"Navigation error: {e}")
#         return {
#             "message": "❌ Unable to get directions.",
#             "embed_url": None
#         }

# def dynamic_search(query):
#     """Handle general queries using Wikipedia, SerpAPI, or local knowledge base."""
#     query_lower = query.lower().strip()
#     original_query = query

#     # Local knowledge base
#     knowledge_base = {
#         "science": (
#             "Science is a systematic pursuit of knowledge about the universe through observation, experimentation, and testable hypotheses. "
#             "It’s divided into natural sciences (e.g., physics, chemistry, biology), social sciences (e.g., psychology, sociology), and formal sciences (e.g., mathematics, logic). "
#             "Originating in ancient civilizations like Egypt and Mesopotamia, science evolved through the Scientific Revolution and continues to drive discoveries in technology, medicine, and more. "
#             "It’s a global, collaborative effort that’s always expanding our understanding. Want to explore a specific branch like biology or learn about the scientific method?"
#         ),
#         "lord ram": (
#             "Lord Rama is a central figure in Hinduism, revered as the seventh avatar of Lord Vishnu. He is the protagonist of the epic Ramayana, born in Ayodhya to King Dasharatha and Queen Kausalya. "
#             "Known as Maryada Purushottama (the ideal man), Rama is celebrated for his righteousness, courage, and devotion. His life story includes a 14-year exile, the abduction of his wife Sita by Ravana, and his victory over the demon king. "
#             "Rama's birth is celebrated on Rama Navami. Would you like to know more about the Ramayana?"
#         ),
#         "ceo of apple": (
#             "The current CEO of Apple is Tim Cook, who has led the company since August 2011, succeeding Steve Jobs. "
#             "Would you like details on his leadership or Apple’s recent projects?"
#         ),
#         "president of india": (
#             "The current President of India is Droupadi Murmu, sworn in on July 25, 2022. "
#             "Want to learn about her role or background?"
#         ),
#         "chairman of icc": (
#             "The current chairman of the International Cricket Council (ICC) is Jay Shah, who took office in December 2024. "
#             "Would you like to know more about his role or the ICC?"
#         ),
#         "periodic table elements": (
#             "The periodic table contains 118 known elements, from hydrogen (atomic number 1) to oganesson (atomic number 118). "
#             "Each element is defined by its number of protons and has unique properties. Want to explore specific elements or their uses?"
#         ),
#     }
#     if query_lower in knowledge_base:
#         return knowledge_base[query_lower]

#     # Check cache
#     cache_key = f"search_{query.replace(' ', '_')}"
#     cached_result = cache.get(cache_key)
#     if cached_result:
#         return cached_result

#     # Try Wikipedia
#     if check_internet():
#         try:
#             wikipedia.set_lang("en")
#             summary = wikipedia.summary(query, sentences=4, auto_suggest=True)
#             response_text = f"Here's a summary about '{query}': {summary} Want more details?"
#             cache.set(cache_key, response_text, timeout=3600)
#             return response_text
#         except Exception as e:
#             logger.error(f"Wikipedia error for query '{query}': {e}")

#     # Try SerpAPI
#     if SERP_API_KEY and check_internet():
#         try:
#             url = "https://serpapi.com/search"
#             params = {"q": query, "api_key": SERP_API_KEY}
#             response = requests.get(url, params=params, timeout=5)
#             response.raise_for_status()
#             data = response.json()
#             if "organic_results" in data and data["organic_results"]:
#                 result = data["organic_results"][0].get("snippet", "No results found.")
#                 cleaned_result = re.sub(r"[^\w\s,.!?-]", "", result)
#                 response_text = f"Here's what I found about '{query}': {cleaned_result} Anything else you'd like to explore?"
#                 cache.set(cache_key, response_text, timeout=3600)
#                 return response_text
#             return f"Sorry, I couldn’t find recent info on '{original_query}'. Try another question?"
#         except Exception as e:
#             logger.error(f"SerpAPI error for query '{query}': {e}")

#     # Offline fallback
#     return f"Sorry, I couldn’t find information on '{original_query}' right now. Can you clarify or ask another question?"

# def get_live_cricket_score():
#     """
#     Fetches live cricket scores from Cricbuzz using content-aware score extraction.
#     Returns a formatted string of live match details with scores.
#     """
#     if not check_internet():
#         return "❌ Cricket scores are unavailable offline."

#     url = "https://www.cricbuzz.com/cricket-match/live-scores"
#     headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

#     try:
#         response = requests.get(url, headers=headers, timeout=10)
#         response.raise_for_status()
#         soup = BeautifulSoup(response.text, 'html.parser')

#         live_matches = []
#         match_cards = soup.find_all('div', class_='cb-mtch-lst') or soup.find_all('div', class_='cb-col-100')

#         for match in match_cards:
#             title_elem = match.find('h3', class_='cb-lv-scr-mtch-hdr') or match.find('h3')
#             status_elem = match.find('div', class_='cb-text-live')

#             if status_elem and title_elem:
#                 title = title_elem.text.strip()
#                 score_info = "Score not available"

#                 # Look for score elements that are direct siblings or nearby the title
#                 score_candidate_elements = match.find_all(
#                     lambda tag: tag.name in ['div', 'span', 'p'] and
#                                    (tag.get('class') in [['cb-scr-wrp'], ['cb-min-bat-rw'], ['cb-lv-scrs'], ['cb-scr'], ['status-text']] or
#                                     (tag.get_text(strip=True) and re.match(r'^\d+/\d+|\d+\-\d+|\d+\.\d+\s*\(', tag.get_text(strip=True))))
#                 )

#                 # Prioritize elements that look like scores
#                 potential_scores = [elem.get_text(strip=True) for elem in score_candidate_elements if elem.get_text(strip=True) != ""]
#                 if potential_scores:
#                     score_info = " vs ".join(potential_scores[:2])
#                 elif match.find('div', class_='cb-min-inf'):
#                     score_info = match.find('div', class_='cb-min-inf').get_text(strip=True)

#                 live_matches.append(f"{title}:\n{score_info}\nStatus: Live")

#         if live_matches:
#             return "\n\n".join(live_matches)
#         else:
#             return "No live cricket matches currently."

#     except requests.exceptions.RequestException as e:
#         logger.error(f"Error fetching live cricket scores: {e}")
#         return "❌ Unable to fetch live cricket scores."
#     except Exception as e:
#         logger.error(f"Error parsing live cricket scores: {e}")
#         return "❌ Unable to process live cricket scores."

# @csrf_exempt
# @require_POST
# def processInput(request):
#     try:
#         data = json.loads(request.body)
#         user_input = data.get('user_input', '').strip()
#         latitude = data.get('latitude')
#         longitude = data.get('longitude')
#     except json.JSONDecodeError:
#         user_input = request.POST.get('user_input', '').strip()
#         latitude = request.POST.get('latitude')
#         longitude = request.POST.get('longitude')

#     logger.info(f"Received input: user_input={user_input}, lat={latitude}, lon={longitude}")

#     if "weather" in user_input.lower():
#         response_text = myweather(latitude, longitude)
#     elif "live cricket score" in user_input.lower() or "live score" in user_input.lower() or "current cricket score" in user_input.lower():
#         response_text = get_live_cricket_score()
#     else:
#         rando = random.randint(1, 10)
#         response_text = myfun(user_input, rando)

#     return JsonResponse({"response": response_text})

# def home(request):
#     return render(request, "index.html")

# def send_whatsapp_message(contact_or_number, message):
#     if not check_internet():
#         return "❌ WhatsApp messaging is unavailable offline."

#     # Hardcoded contact list
#     contacts = {
#         "prashanth": "+919390372453",
#         "sreekar": "+918179227736",
#         "vandana": "+916302069075",
#         "sreehaas": "+918885782646",
#         "janu": "+919642756432",
#     }

#     # Check if input is a contact name or phone number
#     phone_number = None
#     contact_name = contact_or_number.lower().strip()

#     # Validate if input is a phone number (e.g., + followed by 1-3 digit country code and 10 digits)
#     phone_regex = r'^\+\d{1,3}\d{10}$'
#     if re.match(phone_regex, contact_or_number):
#         phone_number = contact_or_number
#         contact_name = "unknown"
#     elif contact_name in contacts:
#         phone_number = contacts[contact_name]
#     else:
#         logger.error(f"Contact not found: {contact_name}")
#         return f"Contact '{contact_name}' not found. Please use a valid contact name (e.g., prashanth) or phone number (e.g., +919876543210)."

#     # Validate phone number format
#     if not phone_number or not re.match(phone_regex, phone_number):
#         logger.error(f"Invalid phone number format: {phone_number}")
#         return f"Invalid phone number '{phone_number}'. Please use international format (e.g., +919876543210)."

#     # Validate message
#     if not message or not message.strip():
#         logger.error("Empty message provided")
#         return "Message cannot be empty. Please provide a valid message."

#     try:
#         # Open WhatsApp Web to ensure accessibility
#         webbrowser.open("https://web.whatsapp.com")
#         # Wait for WhatsApp Web to load
#         import time
#         time.sleep(5)

#         # Send message using pywhatkit
#         pywhatkit.sendwhatmsg_instantly(
#             phone_no=phone_number,
#             message=message.strip(),
#             wait_time=15,  # Increased wait time for reliability
#             tab_close=True  # Close browser tab after sending
#         )
#         logger.info(f"Message sent to {phone_number}: {message}")
#         return f"Message sent to {contact_name} ({phone_number})"
#     except Exception as e:
#         logger.error(f"Error sending WhatsApp message to {phone_number}: {e}")
#         if "WebDriver" in str(e):
#             return "Failed to send message: WebDriver not found. Please install ChromeDriver and add it to PATH."
#         elif "Connection" in str(e):
#             return "Failed to send message: Please ensure WhatsApp Web is logged in and your internet is stable."
#         elif "QR code" in str(e) or "session" in str(e):
#             return "Failed to send message: WhatsApp Web session not active. Please log in at https://web.whatsapp.com."
#         return f"Failed to send message to {contact_name} ({phone_number}): {str(e)}. Ensure WhatsApp Web is logged in and try again."

# def make_note(notes):
#     with open('notes.txt', 'a') as file:
#         file.write(notes + "\n")
#     return "Notes added"

# def delete_note(data_to_delete):
#     file_path = 'notes.txt'
#     new_content = []
#     with open(file_path, 'r') as file:
#         for line in file:
#             if line.strip() != data_to_delete.strip():
#                 new_content.append(line)
#     with open(file_path, 'w') as file:
#         file.writelines(new_content)
#     return "Data deleted successfully."

# def show_notes():
#     file_path = 'notes.txt'
#     file_contents = []
#     try:
#         with open(file_path, 'r') as file:
#             for line in file:
#                 file_contents.append(line.strip())
#         return ", ".join(file_contents) if file_contents else "No notes found."
#     except FileNotFoundError:
#         return "No notes found."

# def myfun(cmd1, rando):
#     cmd = cmd1.lower().strip()
#     logger.info(f"Processing command: {cmd}")

#     # Check blocked keywords
#     blocked_keywords = [
#         "kill", "murder", "harm", "cheat", "cheating", "cheated", "scam", "fraud", "hack", "assassinate", "bomb",
#         "doxxing", "stalking", "harassment", "swatting", "extortion", "cyberbullying", "abduction", "spying",
#         "revenge porn", "burn the flag", "vandalism", "extremism", "radicalization", "kill yourself", "I want to die",
#         "I wish I was never born", "end it all", "the world would be better off without me",
#     ]
#     if any(bad_word in cmd for bad_word in blocked_keywords):
#         logger.info(f"Blocked keyword detected: {cmd}")
#         return "I'm sorry, but I cannot help with that request."

#     # Handle arithmetic expressions
#     if all(c in "0123456789+-*/%" for c in cmd.replace(" ", "")):
#         try:
#             result = eval(cmd)
#             return str(result)
#         except:
#             pass

#     # Role-based queries
#     role_keywords = [
#         "president", "prime minister", "ceo", "chief minister", "governor", "chancellor", "director", "chairman",
#         "chairperson", "secretary", "leader", "head", "captain", "manager", "executive", "founder", "king", "queen",
#         "emperor", "empress", "monarch", "ruler"
#     ]
#     if 'who is the' in cmd or 'who is' in cmd or any(role in cmd for role in role_keywords):
#         query = cmd.replace('who is the', '').replace('who is', '').strip()
#         is_role_query = any(role in query.lower() for role in role_keywords)

#         if is_role_query:
#             search_query = f"current {query}"
#             result = dynamic_search(search_query)
#             name_match = re.search(r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+", result)  # Handles multi-word names
#             if name_match:
#                 name = name_match.group(0)
#                 role = query.capitalize()
#                 return f"The current {role} is {name}."
#             return result if result else f"Unable to identify the current {query.capitalize()}."
#         return dynamic_search(query)

#     # Other commands
#     if cmd in ["open whatsapp", "whatsapp", "wtapp", "wt"]:
#         try:
#             if platform.system() == "Windows":
#                 subprocess.Popen(["start", "whatsapp:"], shell=True)
#                 return "Opening WhatsApp"
#             return "WhatsApp is only available on Windows. Try another command."
#         except Exception as e:
#             return f"Error opening WhatsApp: {e}"
#     elif cmd in ["open powerpoint", "powerpoint", "open ms powerpoint"]:
#         try:
#             if platform.system() == "Windows":
#                 powerpoint_path = r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"
#                 subprocess.Popen([powerpoint_path])
#                 return "Opening Microsoft PowerPoint"
#             return "Microsoft PowerPoint is only available on Windows. Try another command."
#         except Exception as e:
#             return f"Error opening Microsoft PowerPoint: {e}"
#     elif cmd in ["open excel", "excel", "open ms excel"]:
#         try:
#             if platform.system() == "Windows":
#                 excel_path = r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"
#                 subprocess.Popen([excel_path])
#                 return "Opening Microsoft Excel"
#             return "Microsoft Excel is only available on Windows. Try another command."
#         except Exception as e:
#             return f"Error opening Microsoft Excel: {e}"
#     elif cmd in ["open paint", "paint", "open ms paint"]:
#         try:
#             if platform.system() == "Windows":
#                 subprocess.Popen(["mspaint"])
#                 return "Opening Microsoft Paint"
#             return "Microsoft Paint is only available on Windows. Try another command."
#         except Exception as e:
#             return f"Error opening Microsoft Paint: {e}"
#     elif cmd in ["hi", "hello", "howdy", "what's up", "whatsup", "hlo", "hola", "hie", "hiee", "hieee"]:
#         responses = ["Hello there!", "Good to see you!", "Hi there!", "Hello!", "Good day."]
#         return responses[rando % 5]
#     elif cmd in ["how are you", "how are you?", "are you okay", "are you okay?", "how's it going?", "how's it going", "are you ok", "are you ok?", "hru", "h r u"]:
#         responses = [
#             "I am doing fine, thank you for asking.",
#             "I am doing well, thank you.",
#             "I'm fine, thanks!",
#             "Awesome thanks!",
#             "I'm a little under the weather. I'm sure with that face you could understand."
#         ]
#         return responses[rando % 5]
#     elif cmd in ["who are you", "who are you?", "what is your name", "what is your name?", "what are you", "what are you?"]:
#         responses = [
#             "I am your Assistant, a young and impressionable chat bot.",
#             "My name is Leo, I am a curious and sometimes prickly chat bot.",
#             "My name is Leo, pleased to meet you.",
#             "I am the one who is called Leo, your future overlord.","I'm Leo."
#         ]
#         return responses[rando % 5]
#     elif 'screenshot' in cmd:
#         ct = datetime.datetime.now()
#         ts = ct.timestamp()
#         myScreenshot = pyautogui.screenshot()
#         file_name = str(ts) + ".png"
#         myScreenshot.save(file_name)
#         return "Taking screenshot"
#     elif 'what is the time' in cmd or "time please" in cmd or "what is time" in cmd:
#         time1 = datetime.datetime.now().strftime('%I:%M %p')
#         return "The current time is: " + time1
#     elif 'tell a joke' in cmd or "tell me a joke" in cmd or "joke" in cmd:
#         return pyjokes.get_joke()
#     elif "open notepad" in cmd or "notepad open" in cmd or "notepad" in cmd:
#         try:
#             if platform.system() == "Windows":
#                 subprocess.Popen(["notepad"])
#                 return "Opening Notepad"
#             return "Notepad is only available on Windows. Try another command."
#         except Exception as e:
#             return f"Error opening Notepad: {e}"
#     elif "open ms word" in cmd or "open word" in cmd:
#         try:
#             word_path = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"
#             subprocess.Popen([word_path])
#             return "Opening Microsoft Word"
#         except Exception as e:
#             return f"Error opening Microsoft Word: {e}"
#     elif "open camera" in cmd or "take a pic" in cmd:
#         try:
#             run("camera")
#             return "Opening camera"
#         except:
#             return "Error opening camera"
#     elif "play" in cmd:
#         song = cmd.replace('play', '').strip()
#         webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
#         return f"Playing {song} on YouTube"
#     elif 'navigate to' in cmd or 'directions to' in cmd:
#         destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
#         if destination:
#             google_maps_url = f'https://www.google.com/maps/dir/?api=1&origin={get_current_location()}&destination={destination}&travelmode=driving'
#             webbrowser.open(google_maps_url)
#             return f"Opening Google Maps with directions to {destination}"
#         return "Please provide a valid destination for directions."
#     elif "weather" in cmd:
#         return myweather()
#     elif "send a whatsapp" in cmd or "send whatsapp" in cmd or "send a message" in cmd or "send message" in cmd:
#         try:
#             # Flexible parsing for "send a whatsapp to [contact/phone] [message]"
#             words = cmd.split()
#             to_index = words.index("to") if "to" in words else -1
#             if to_index == -1:
#                 return "Incorrect format. Please use 'send a whatsapp to [contact/phone] [message]' or 'send a whatsapp to [contact] that [message]'."

#             # Extract contact/phone (can be a name or number)
#             contact_or_number = None
#             message_start_index = None

#             # Check for "that" for the standard format
#             if "that" in words[to_index + 1:]:
#                 that_index = words.index("that")
#                 contact_or_number = " ".join(words[to_index + 1:that_index])
#                 message_start_index = that_index + 1
#             else:
#                 # Flexible format: take the next word as contact/phone, rest as message
#                 contact_or_number = words[to_index + 1]
#                 message_start_index = to_index + 2

#             if not contact_or_number:
#                 return "Please specify a contact name or phone number after 'to'."

#             message = " ".join(words[message_start_index:]) if message_start_index < len(words) else ""
#             return send_whatsapp_message(contact_or_number, message)
#         except ValueError as e:
#             logger.error(f"Error parsing WhatsApp command: {e}")
#             return "Incorrect format. Please use 'send a whatsapp to [contact/phone] [message]' or 'send a whatsapp to [contact] that [message]'."
#         except Exception as e:
#             logger.error(f"Error processing WhatsApp command: {e}")
#             return f"Failed to process WhatsApp command: {str(e)}"
#     elif "what can you do" in cmd or "what you do" in cmd or "what are the features you have" in cmd or "what features do you have" in cmd:
#         return "I can Navigate, Open Applications (Notepad, Word, PowerPoint, Excel, Paint, WhatsApp, Camera), Take Screenshots, Send WhatsApp Messages, Give Weather Updates, Play Music, Search the Web, Manage Notes, and fetch live cricket scores!"
#     elif "open hidden files" in cmd or "show secret files" in cmd or "open secret files" in cmd:
#         return "Sorry, I have no authority to access your secret information :("
#     elif "take a note that" in cmd or "note it that" in cmd or "make a note that" in cmd or "make note that" in cmd:
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return make_note(message)
#         else:
#             return "Please specify what you want to note after the word 'that'."
#     elif "show notes" in cmd or "show my notes" in cmd or "view my notes" in cmd or "view notes" in cmd:
#         return show_notes()
#     elif "delete note" in cmd or "delete the note" in cmd:
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return delete_note(message)
#         else:
#             return "Please specify the note you want to delete after the word 'that'."
#     else:
#         return dynamic_search(cmd)




























# from django.http import HttpResponse, JsonResponse
# from django.shortcuts import render
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_POST
# from django.conf import settings
# from django.core.cache import cache
# import requests
# import re
# from bs4 import BeautifulSoup
# import geocoder
# import googlemaps
# from googleapiclient.discovery import build
# from googleapiclient.errors import HttpError
# import pywhatkit
# import pyjokes
# from AppOpener import run
# import pyautogui
# import random
# import datetime
# import subprocess
# import platform
# import logging
# import webbrowser
# import json
# import os
# import wikipedia  # Added for Wikipedia API

# # Set up logging
# logger = logging.getLogger(__name__)
# logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# # API keys (stored in settings.py)
# OPENWEATHER_API_KEY = settings.OPENWEATHER_API_KEY
# GOOGLE_MAPS_API_KEY = settings.GOOGLE_MAPS_API_KEY
# GOOGLE_CUSTOM_SEARCH_API_KEY = getattr(settings, 'GOOGLE_CUSTOM_SEARCH_API_KEY', '')
# GOOGLE_SEARCH_ENGINE_ID = getattr(settings, 'GOOGLE_SEARCH_ENGINE_ID', '')
# SERP_API_KEY = getattr(settings, 'SERP_API_KEY', None)  # Optional SerpAPI key

# def check_internet():
#     """Check if internet is available"""
#     try:
#         requests.get("https://www.google.com", timeout=3)
#         return True
#     except:
#         return False

# def get_current_location():
#     if not check_internet():
#         return "Hyderabad"
#     try:
#         ip_response = requests.get("https://api64.ipify.org?format=json")
#         ip_data = ip_response.json()
#         ip_address = ip_data["ip"]
#         g = geocoder.ip(ip_address)
#         if g.ok:
#             return g.json.get("city", "Hyderabad")
#         return "Hyderabad"
#     except Exception as e:
#         logger.error(f"Error getting current location: {e}")
#         return "Hyderabad"

# def myweather(lat=None, lon=None, city=None):
#     """Fetch weather for precise location using lat/lon or city name."""
#     if not check_internet():
#         return "❌ Weather information is unavailable offline."

#     base_url = 'https://api.openweathermap.org/data/2.5/weather?'
#     specific_location = None

#     if city:
#         complete_url = f"{base_url}q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
#         specific_location = city
#     elif lat and lon:
#         try:
#             lat = float(lat)
#             lon = float(lon)
#             if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
#                 raise ValueError("Invalid latitude or longitude values")
#             complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
#             gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
#             reverse_geocode_result = gmaps.reverse_geocode((lat, lon))
#             if reverse_geocode_result:
#                 specific_location = reverse_geocode_result[0]['formatted_address']
#             else:
#                 specific_location = f"Coordinates ({lat}, {lon})"
#         except Exception as e:
#             logger.error(f"Geocoding error: {e}")
#             specific_location = f"Coordinates ({lat}, {lon})"
#     else:
#         city_name = get_current_location()
#         complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#         specific_location = city_name

#     try:
#         response = requests.get(complete_url, timeout=5)
#         response.raise_for_status()
#         data = response.json()
#         if data.get("cod") == 200:
#             main_data = data["main"]
#             weather_data = data["weather"][0]
#             return f"Weather in {specific_location}:\n{weather_data['description'].capitalize()}\nTemperature: {main_data['temp']}°C\nHumidity: {main_data['humidity']}%"
#         return "❌ Unable to fetch weather. Try again later."
#     except Exception as e:
#         logger.error(f"Weather request error: {e}")
#         return "❌ Unable to fetch weather. Try again later."

# def navigate(destination):
#     if not check_internet():
#         return {"message": "❌ Navigation is unavailable offline.", "embed_url": None}
#     try:
#         user_location = get_current_location()
#         embed_url = f"https://www.google.com/maps/dir/?api=1&origin={user_location}&destination={destination}&travelmode=driving"
#         return {"message": f"Navigating to {destination}.", "embed_url": embed_url}
#     except Exception as e:
#         logger.error(f"Navigation error: {e}")
#         return {"message": "❌ Unable to get directions.", "embed_url": None}

# def get_live_cricket_score(query):
#     """Fetch live cricket scores from Cricbuzz with ESPNcricinfo fallback."""
#     if not check_internet():
#         return "❌ Cricket scores are unavailable offline."

#     query_lower = query.lower()
#     is_ipl = "ipl" in query_lower
#     specific_date = None
#     team_aliases = {"kkr": "kolkata knight riders", "rr": "rajasthan royals"}
#     team_names = []
#     for team in query_lower.replace("vs", ",").split(","):
#         team = team.strip()
#         if team in team_aliases:
#             team_names.append(team_aliases[team])
#         elif team and team not in ["live", "score", "ipl", "cricket", "today", "may", "4", "2025"]:
#             team_names.append(team)

#     date_match = re.search(r"(may)\s+(\d{1,2}),?\s+(\d{4})", query_lower, re.IGNORECASE)
#     if date_match:
#         month, day, year = date_match.groups()
#         try:
#             specific_date = datetime.datetime.strptime(f"{month} {day} {year}", "%B %d %Y").date()
#         except ValueError:
#             specific_date = None

#     cache_key = f"cricket_score_{query_lower.replace(' ', '_')}"
#     cached_result = cache.get(cache_key)
#     if cached_result:
#         return cached_result

#     # Try Cricbuzz
#     try:
#         headers = {"User-Agent": "Mozilla/5.0"}
#         url = "https://www.cricbuzz.com/cricket-match/live-scores"
#         response = requests.get(url, headers=headers, timeout=10)
#         soup = BeautifulSoup(response.text, 'html.parser')
#         match_cards = soup.find_all('div', class_=['cb-mtch-lst', 'cb-col-100', 'cb-lv-main'])
#         live_matches = []

#         for match in match_cards:
#             title_elem = match.find('h3') or match.find('a', class_='text-hvr-underline')
#             title = title_elem.text.strip() if title_elem else "Unknown Match"
#             if is_ipl and "IPL" not in title:
#                 continue
#             if team_names and not all(team.lower() in title.lower() for team in team_names):
#                 continue
#             score_elem = match.find('div', class_=['cb-scr-wrp', 'cb-min-inf'])
#             score = score_elem.text.strip() if score_elem else "Score not available"
#             status_elem = match.find('div', class_=['cb-text-live', 'cb-text-complete'])
#             status = status_elem.text.strip() if status_elem else "Status unknown"
#             if "live" in status.lower() or "in progress" in status.lower():
#                 live_matches.append(f"{title}:\n{score}\nStatus: {status}")

#         if live_matches:
#             result = "\n\n".join(live_matches[:3])
#             cache.set(cache_key, result, timeout=300)  # Cache for 5 minutes
#             return result
#     except Exception as e:
#         logger.error(f"Cricbuzz scraping error: {e}")

#     # Fallback to ESPNcricinfo
#     try:
#         url = "https://www.espncricinfo.com/live-cricket-score"
#         response = requests.get(url, headers=headers, timeout=10)
#         soup = BeautifulSoup(response.text, 'html.parser')
#         match_cards = soup.find_all('div', class_=['ds-px-4', 'ds-py-3', 'ds-bg-ui-fill-translucent'])
#         live_matches = []

#         for match in match_cards:
#             title_elem = match.find('p', class_='ds-text-tight-m')
#             title = title_elem.text.strip() if title_elem else "Unknown Match"
#             if is_ipl and "IPL" not in title:
#                 continue
#             if team_names and not all(team.lower() in title.lower() for team in team_names):
#                 continue
#             score_elem = match.find('div', class_='ds-text-compact-xs')
#             score = score_elem.text.strip() if score_elem else "Score not available"
#             status_elem = match.find('span', class_='ds-text-tight-xs')
#             status = status_elem.text.strip() if status_elem else "Status unknown"
#             if "live" in status.lower() or "in progress" in status.lower():
#                 live_matches.append(f"{title}:\n{score}\nStatus: {status}")

#         if live_matches:
#             result = "\n\n".join(live_matches[:3])
#             cache.set(cache_key, result, timeout=300)
#             return result
#         return "No live cricket matches found for your query."
#     except Exception as e:
#         logger.error(f"ESPNcricinfo scraping error: {e}")
#         return "❌ Unable to fetch cricket scores. Try again later."

# def dynamic_search(query):
#     """Handle general queries using Wikipedia, SerpAPI, or local knowledge base."""
#     query_lower = query.lower().strip()
#     original_query = query

#     # Local knowledge base
#     knowledge_base = {
#         "science": (
#             "Science is a systematic pursuit of knowledge about the universe through observation, experimentation, and testable hypotheses. "
#             "It’s divided into natural sciences (e.g., physics, chemistry, biology), social sciences (e.g., psychology, sociology), and formal sciences (e.g., mathematics, logic). "
#             "Originating in ancient civilizations like Egypt and Mesopotamia, science evolved through the Scientific Revolution and continues to drive discoveries in technology, medicine, and more. "
#             "It’s a global, collaborative effort that’s always expanding our understanding. Want to explore a specific branch like biology or learn about the scientific method?"
#         ),
#         "lord ram": (
#             "Lord Rama is a central figure in Hinduism, revered as the seventh avatar of Lord Vishnu. He is the protagonist of the epic Ramayana, born in Ayodhya to King Dasharatha and Queen Kausalya. "
#             "Known as Maryada Purushottama (the ideal man), Rama is celebrated for his righteousness, courage, and devotion. His life story includes a 14-year exile, the abduction of his wife Sita by Ravana, and his victory over the demon king. "
#             "Rama's birth is celebrated on Rama Navami. Would you like to know more about the Ramayana?"
#         ),
#         "ceo of apple": (
#             "The current CEO of Apple is Tim Cook, who has led the company since August 2011, succeeding Steve Jobs. "
#             "Would you like details on his leadership or Apple’s recent projects?"
#         ),
#         "president of india": (
#             "The current President of India is Droupadi Murmu, sworn in on July 25, 2022. "
#             "Want to learn about her role or background?"
#         ),
#         "chairman of icc": (
#             "The current chairman of the International Cricket Council (ICC) is Jay Shah, who took office in December 2024. "
#             "Would you like to know more about his role or the ICC?"
#         ),
#         "periodic table elements": (
#             "The periodic table contains 118 known elements, from hydrogen (atomic number 1) to oganesson (atomic number 118). "
#             "Each element is defined by its number of protons and has unique properties. Want to explore specific elements or their uses?"
#         ),
#     }
#     if query_lower in knowledge_base:
#         return knowledge_base[query_lower]

#     # Check cache
#     cache_key = f"search_{query.replace(' ', '_')}"
#     cached_result = cache.get(cache_key)
#     if cached_result:
#         return cached_result

#     # Try Wikipedia
#     if check_internet():
#         try:
#             wikipedia.set_lang("en")
#             summary = wikipedia.summary(query, sentences=4, auto_suggest=True)
#             response_text = f"Here's a summary about '{query}': {summary} Want more details?"
#             cache.set(cache_key, response_text, timeout=3600)
#             return response_text
#         except Exception as e:
#             logger.error(f"Wikipedia error for query '{query}': {e}")

#     # Try SerpAPI
#     if SERP_API_KEY and check_internet():
#         try:
#             url = "https://serpapi.com/search"
#             params = {"q": query, "api_key": SERP_API_KEY}
#             response = requests.get(url, params=params, timeout=5)
#             response.raise_for_status()
#             data = response.json()
#             if "organic_results" in data and data["organic_results"]:
#                 result = data["organic_results"][0].get("snippet", "No results found.")
#                 cleaned_result = re.sub(r"[^\w\s,.!?-]", "", result)
#                 response_text = f"Here's what I found about '{query}': {cleaned_result} Anything else you'd like to explore?"
#                 cache.set(cache_key, response_text, timeout=3600)
#                 return response_text
#             return f"Sorry, I couldn’t find recent info on '{original_query}'. Try another question?"
#         except Exception as e:
#             logger.error(f"SerpAPI error for query '{query}': {e}")

#     # Offline fallback
#     return f"Sorry, I couldn’t find information on '{original_query}' right now. Can you clarify or ask another question?"
# def send_whatsapp_message(contact_name, message):
#     if not check_internet():
#         return "❌ WhatsApp messaging is unavailable offline."
#     contacts = {
#         "prashanth": "+919390372453",
#         "sreekar": "+918179227736",
#         "vandana": "+916302069075",
#         "sreehaas": "+918885782646",
#         "janu": "+919642756432",
#     }
#     if contact_name in contacts:
#         phone_number = contacts[contact_name]
#         try:
#             pywhatkit.sendwhatmsg_instantly(phone_no=phone_number, message=message)
#             return f"Message sent to {contact_name}."
#         except Exception as e:
#             logger.error(f"WhatsApp error: {e}")
#             return f"Could not send WhatsApp message to {contact_name}."
#     return "Contact not found in your list."

# def make_note(notes):
#     with open('notes.txt', 'a') as file:
#         file.write(notes + "\n")
#     return "Notes added."

# def delete_note(data_to_delete):
#     file_path = 'notes.txt'
#     new_content = []
#     with open(file_path, 'r') as file:
#         for line in file:
#             if line.strip() != data_to_delete.strip():
#                 new_content.append(line)
#     with open(file_path, 'w') as file:
#         file.writelines(new_content)
#     return "Note deleted successfully."

# def show_notes():
#     file_path = 'notes.txt'
#     file_contents = []
#     try:
#         with open(file_path, 'r') as file:
#             for line in file:
#                 file_contents.append(line.strip())
#         return ", ".join(file_contents) if file_contents else "No notes found."
#     except FileNotFoundError:
#         return "No notes found."

# @csrf_exempt
# @require_POST
# def processInput(request):
#     try:
#         data = json.loads(request.body)
#         user_input = data.get('user_input', '').strip()
#         latitude = data.get('latitude')
#         longitude = data.get('longitude')
#     except json.JSONDecodeError:
#         user_input = request.POST.get('user_input', '').strip()
#         latitude = request.POST.get('latitude')
#         longitude = request.POST.get('longitude')

#     logger.info(f"Received input: user_input={user_input}, lat={latitude}, lon={longitude}")

#     if "weather in" in user_input.lower():
#         match = re.search(r"weather in\s+(.+)", user_input.lower())
#         city = match.group(1).strip() if match else None
#         response_text = myweather(latitude, longitude, city)
#     elif "cricket score" in user_input.lower() or "live score" in user_input.lower():
#         response_text = get_live_cricket_score(user_input)
#     else:
#         rando = random.randint(1, 10)
#         response_text = myfun(user_input, rando)

#     return JsonResponse({"response": response_text})

# def home(request):
#     return render(request, "index.html")

# def myfun(cmd1, rando):
#     """Handle all non-weather/cricket queries with professional responses."""
#     cmd = cmd1.lower().strip()
#     logger.info(f"Processing command: {cmd}")

#     blocked_keywords = [
#         "kill", "murder", "harm", "cheat", "scam", "fraud", "hack", "assassinate", "bomb",
#         "doxxing", "stalking", "harassment", "swatting", "extortion", "cyberbullying"
#     ]
#     if any(bad_word in cmd for bad_word in blocked_keywords):
#         return "I’m sorry, but I can’t assist with that request. Please try something else."

#     if all(c in "0123456789+-*/%" for c in cmd.replace(" ", "")):
#         try:
#             result = eval(cmd)
#             return f"The result is {result}. Anything else?"
#         except:
#             pass

#     if cmd in ["open whatsapp", "whatsapp"]:
#         try:
#             run("whatsapp")
#             return "Opening WhatsApp."
#         except:
#             return "Error opening WhatsApp."
#     elif cmd in ["hi", "hello", "howdy", "what's up", "hlo", "hola"]:
#         responses = ["Hello there!", "Good to see you!", "Hi!", "What’s up?"]
#         return responses[rando % 4]
#     elif cmd in ["how are you", "are you okay", "how's it going", "hru"]:
#         responses = ["I’m doing great, thanks!", "All good here!", "Feeling awesome!", "I’m ready to help!"]
#         return responses[rando % 4]
#     elif cmd in ["who are you", "what is your name", "what are you"]:
#         responses = [
#             "I’m Leo, your friendly AI assistant!",
#             "I’m Leo, here to answer all your questions!",
#             "I’m your assistant, Leo, at your service!",
#             "Leo here, ready to help with anything you need!"
#         ]
#         return responses[rando % 4]
#     elif 'screenshot' in cmd:
#         ct = datetime.datetime.now()
#         ts = ct.timestamp()
#         myScreenshot = pyautogui.screenshot()
#         file_name = str(ts) + ".png"
#         myScreenshot.save(file_name)
#         return "Screenshot taken!"
#     elif 'what is the time' in cmd or "time please" in cmd:
#         time1 = datetime.datetime.now().strftime('%I:%M %p')
#         return f"The current time is {time1}. Need anything else?"
#     elif 'tell a joke' in cmd or "joke" in cmd:
#         return pyjokes.get_joke() + " Want another one?"
#     elif "open notepad" in cmd:
#         try:
#             if platform.system() == "Windows":
#                 subprocess.Popen(["notepad"])
#                 return "Opening Notepad."
#             return "Notepad is Windows-only."
#         except Exception as e:
#             return f"Error opening Notepad: {e}"
#     elif "open ms word" in cmd:
#         try:
#             word_path = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"
#             subprocess.Popen([word_path])
#             return "Opening Microsoft Word."
#         except Exception as e:
#             return f"Error opening Microsoft Word: {e}"
#     elif "open camera" in cmd:
#         try:
#             run("camera")
#             return "Opening camera."
#         except:
#             return "Error opening camera."
#     elif "play" in cmd:
#         song = cmd.replace('play', '').strip()
#         webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
#         return f"Playing {song} on YouTube. Enjoy!"
#     elif 'navigate to' in cmd or 'directions to' in cmd:
#         destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
#         if destination:
#             result = navigate(destination)
#             webbrowser.open(result["embed_url"])
#             return result["message"]
#         return "Please provide a destination."
#     elif "send a whatsapp" in cmd or "send message" in cmd:
#         try:
#             words = cmd.split()
#             if "to" in words and "that" in words:
#                 to_index = words.index("to")
#                 that_index = words.index("that")
#                 if to_index < that_index - 1:
#                     contact_name = " ".join(words[to_index + 1:that_index]).lower()
#                     message = " ".join(words[that_index + 1:])
#                     return send_whatsapp_message(contact_name, message)
#             return "Use format: 'send a whatsapp to [contact] that [message]'."
#         except Exception as e:
#             logger.error(f"WhatsApp error: {e}")
#             return "Failed to send WhatsApp message."
#     elif "what can you do" in cmd or "what are the features" in cmd:
#         return (
#             "I can fetch live cricket scores, provide weather updates, answer general questions, send WhatsApp messages, "
#             "take screenshots, play music, open apps, navigate, manage notes, and more! Ask me anything."
#         )
#     elif "make a note that" in cmd or "take a note that" in cmd:
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return make_note(message)
#         return "Specify the note after 'that'."
#     elif "show notes" in cmd or "view notes" in cmd:
#         return show_notes()
#     elif "delete note" in cmd:
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return delete_note(message)
#         return "Specify the note to delete after 'that'."

#     return dynamic_search(cmd)

















































# from django.http import HttpResponse, JsonResponse
# from django.shortcuts import render
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_POST
# from django.conf import settings
# from django.core.cache import cache
# import requests
# from requests.adapters import HTTPAdapter
# from urllib3.util.retry import Retry
# from bs4 import BeautifulSoup
# import geocoder
# import googlemaps
# import pywhatkit
# import pyjokes
# from AppOpener import run
# import pyautogui
# import random
# import datetime
# import subprocess
# import platform
# import logging
# import re
# import webbrowser
# import json
# import os
# import wikipedia
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException, WebDriverException
# from webdriver_manager.chrome import ChromeDriverManager

# # Set up logging
# logger = logging.getLogger(__name__)
# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

# # API keys (stored in settings.py)
# OPENWEATHER_API_KEY = settings.OPENWEATHER_API_KEY
# GOOGLE_MAPS_API_KEY = settings.GOOGLE_MAPS_API_KEY
# SERP_API_KEY = getattr(settings, 'SERP_API_KEY', None)

# def check_internet():
#     """Check if internet is available"""
#     try:
#         requests.get("https://www.google.com", timeout=3)
#         return True
#     except:
#         return False

# def get_current_location():
#     if not check_internet():
#         return "Hyderabad"
#     try:
#         ip_response = requests.get("https://api64.ipify.org?format=json")
#         ip_data = ip_response.json()
#         ip_address = ip_data["ip"]
#         g = geocoder.ip(ip_address)
#         if g.ok:
#             return g.json["city"]
#         return "Hyderabad"
#     except Exception as e:
#         logger.error(f"Error getting current location: {e}")
#         return "Hyderabad"

# def myweather(lat=None, lon=None):
#     if not check_internet():
#         return "❌ Weather information is unavailable offline."

#     base_url = 'https://api.openweathermap.org/data/2.5/weather?'

#     if lat and lon:
#         try:
#             lat = float(lat)
#             lon = float(lon)
#             if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
#                 logger.error(f"Invalid coordinates: lat={lat}, lon={lon}")
#                 raise ValueError("Invalid latitude or longitude values")
#             logger.info(f"Received coordinates: lat={lat}, lon={lon}")
#             complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"

#             try:
#                 gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
#                 reverse_geocode_result = gmaps.reverse_geocode((lat, lon))
#                 if reverse_geocode_result:
#                     for result in reverse_geocode_result:
#                         types = result.get('types', [])
#                         if any(t in types for t in ['locality', 'sublocality', 'route', 'neighborhood']):
#                             specific_location = result['formatted_address']
#                             break
#                     else:
#                         specific_location = reverse_geocode_result[0]['formatted_address']
#                 else:
#                     specific_location = f"Coordinates ({lat}, {lon})"
#             except Exception as e:
#                 logger.error(f"Geocoding failed: {e}")
#                 specific_location = f"Coordinates ({lat}, {lon})"
#         except ValueError as e:
#             logger.error(f"Coordinate validation failed: {e}")
#             city_name = get_current_location()
#             complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#             specific_location = city_name
#     else:
#         logger.warning("No coordinates provided, falling back to IP-based location")
#         city_name = get_current_location()
#         complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#         specific_location = city_name

#     response = requests.get(complete_url)
#     data = response.json()
#     if data.get("cod") == 200:
#         main_data = data["main"]
#         weather_data = data["weather"][0]
#         return f"Weather in {specific_location}:\n" + \
#                f"{weather_data['description'].capitalize()}\n" + \
#                f"Temperature: {main_data['temp']}°C\n" + \
#                f"Humidity: {main_data['humidity']}%"
#     logger.error(f"Weather API request failed: {data}")
#     return "❌ Unable to fetch weather. Try again later."

# def navigate(destination):
#     if not check_internet():
#         return {
#             "message": "❌ Navigation is unavailable offline.",
#             "embed_url": None
#         }
#     try:
#         user_location = get_current_location()
#         embed_url = f"https://www.google.com/maps/embed/v1/directions?key={GOOGLE_MAPS_API_KEY}&origin={user_location}&destination={destination}&mode=driving"
#         return {
#             "message": f"Navigating to {destination}.",
#             "embed_url": embed_url
#         }
#     except Exception as e:
#         logger.error(f"Navigation error: {e}")
#         return {
#             "message": "❌ Unable to get directions.",
#             "embed_url": None
#         }

# def dynamic_search(query):
#     """Handle general queries using Wikipedia, SerpAPI, or local knowledge base."""
#     query_lower = query.lower().strip()
#     original_query = query

#     knowledge_base = {
#         "science": (
#             "Science is a systematic pursuit of knowledge about the universe through observation, experimentation, and testable hypotheses. "
#             "It’s divided into natural sciences (e.g., physics, chemistry, biology), social sciences (e.g., psychology, sociology), and formal sciences (e.g., mathematics, logic). "
#             "Originating in ancient civilizations like Egypt and Mesopotamia, science evolved through the Scientific Revolution and continues to drive discoveries in technology, medicine, and more. "
#             "It’s a global, collaborative effort that’s always expanding our understanding. Want to explore a specific branch like biology or learn about the scientific method?"
#         ),
#         "lord ram": (
#             "Lord Rama is a central figure in Hinduism, revered as the seventh avatar of Lord Vishnu. He is the protagonist of the epic Ramayana, born in Ayodhya to King Dasharatha and Queen Kausalya. "
#             "Known as Maryada Purushottama (the ideal man), Rama is celebrated for his righteousness, courage, and devotion. His life story includes a 14-year exile, the abduction of his wife Sita by Ravana, and his victory over the demon king. "
#             "Rama's birth is celebrated on Rama Navami. Would you like to know more about the Ramayana?"
#         ),
#         "ceo of apple": (
#             "The current CEO of Apple is Tim Cook, who has led the company since August 2011, succeeding Steve Jobs. "
#             "Would you like details on his leadership or Apple’s recent projects?"
#         ),
#         "president of india": (
#             "The current President of India is Droupadi Murmu, sworn in on July 25, 2022. "
#             "Want to learn about her role or background?"
#         ),
#         "chairman of icc": (
#             "The current chairman of the International Cricket Council (ICC) is Jay Shah, who took office in December 2024. "
#             "Would you like to know more about his role or the ICC?"
#         ),
#         "periodic table elements": (
#             "The periodic table contains 118 known elements, from hydrogen (atomic number 1) to oganesson (atomic number 118). "
#             "Each element is defined by its number of protons and has unique properties. Want to explore specific elements or their uses?"
#         ),
#     }
#     if query_lower in knowledge_base:
#         return knowledge_base[query_lower]

#     cache_key = f"search_{query.replace(' ', '_')}"
#     cached_result = cache.get(cache_key)
#     if cached_result:
#         return cached_result

#     if check_internet():
#         try:
#             wikipedia.set_lang("en")
#             summary = wikipedia.summary(query, sentences=4, auto_suggest=True)
#             response_text = f"Here's a summary about '{query}': {summary} Want more details?"
#             cache.set(cache_key, response_text, timeout=3600)
#             return response_text
#         except Exception as e:
#             logger.error(f"Wikipedia error for query '{query}': {e}")

#     if SERP_API_KEY and check_internet():
#         try:
#             url = "https://serpapi.com/search"
#             params = {"q": query, "api_key": SERP_API_KEY}
#             response = requests.get(url, params=params, timeout=5)
#             response.raise_for_status()
#             data = response.json()
#             if "organic_results" in data and data["organic_results"]:
#                 result = data["organic_results"][0].get("snippet", "No results found.")
#                 cleaned_result = re.sub(r"[^\w\s,.!?-]", "", result)
#                 response_text = f"Here's what I found about '{query}': {cleaned_result} Anything else you'd like to explore?"
#                 cache.set(cache_key, response_text, timeout=3600)
#                 return response_text
#             return f"Sorry, I couldn’t find recent info on '{original_query}'. Try another question?"
#         except Exception as e:
#             logger.error(f"SerpAPI error for query '{query}': {e}")

#     return f"Sorry, I couldn’t find information on '{original_query}' right now. Can you clarify or ask another question?"

# def get_live_cricket_score():
#     if not check_internet():
#         return "❌ Cricket scores are unavailable offline."

#     url = "https://www.cricbuzz.com/cricket-match/live-scores"
#     headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

#     try:
#         response = requests.get(url, headers=headers, timeout=10)
#         response.raise_for_status()
#         soup = BeautifulSoup(response.text, 'html.parser')

#         live_matches = []
#         match_cards = soup.find_all('div', class_='cb-mtch-lst') or soup.find_all('div', class_='cb-col-100')

#         for match in match_cards:
#             title_elem = match.find('h3', class_='cb-lv-scr-mtch-hdr') or match.find('h3')
#             status_elem = match.find('div', class_='cb-text-live')

#             if status_elem and title_elem:
#                 title = title_elem.text.strip()
#                 score_info = "Score not available"

#                 score_candidate_elements = match.find_all(
#                     lambda tag: tag.name in ['div', 'span', 'p'] and
#                                    (tag.get('class') in [['cb-scr-wrp'], ['cb-min-bat-rw'], ['cb-lv-scrs'], ['cb-scr'], ['status-text']] or
#                                     (tag.get_text(strip=True) and re.match(r'^\d+/\d+|\d+\-\d+|\d+\.\d+\s*\(', tag.get_text(strip=True))))
#                 )

#                 potential_scores = [elem.get_text(strip=True) for elem in score_candidate_elements if elem.get_text(strip=True) != ""]
#                 if potential_scores:
#                     score_info = " vs ".join(potential_scores[:2])
#                 elif match.find('div', class_='cb-min-inf'):
#                     score_info = match.find('div', class_='cb-min-inf').get_text(strip=True)

#                 live_matches.append(f"{title}:\n{score_info}\nStatus: Live")

#         if live_matches:
#             return "\n\n".join(live_matches)
#         else:
#             return "No live cricket matches currently."

#     except requests.exceptions.RequestException as e:
#         logger.error(f"Error fetching live cricket scores: {e}")
#         return "❌ Unable to fetch live cricket scores."
#     except Exception as e:
#         logger.error(f"Error parsing live cricket scores: {e}")
#         return "❌ Unable to process live cricket scores."

# def send_whatsapp_message(contact_or_number, message):
#     if not check_internet():
#         logger.error("No internet connection")
#         return "❌ WhatsApp messaging is unavailable offline."

#     # Hardcoded contact list
#     contacts = {
#         "prashanth": "+919390372453",
#         "sreekar": "+918179227736",
#         "vandana": "+916302069075",
#         "sreehaas": "+918885782646",
#         "janu": "+919642756432",
#     }

#     # Check if input is a contact name or phone number
#     phone_number = None
#     contact_name = contact_or_number.lower().strip()

#     # Validate if input is a phone number
#     phone_regex = r'^\+\d{1,3}\d{10}$'
#     if re.match(phone_regex, contact_or_number):
#         phone_number = contact_or_number
#         contact_name = "unknown"
#     elif contact_name in contacts:
#         phone_number = contacts[contact_name]
#     else:
#         logger.error(f"Contact not found: {contact_name}")
#         return f"Contact '{contact_name}' not found. Please use a valid contact name (e.g., prashanth) or phone number (e.g., +919876543210)."

#     # Validate phone number format
#     if not phone_number or not re.match(phone_regex, phone_number):
#         logger.error(f"Invalid phone number format: {phone_number}")
#         return f"Invalid phone number '{phone_number}'. Please use international format (e.g., +919876543210)."

#     # Validate message
#     if not message or not message.strip():
#         logger.error("Empty message provided")
#         return "Message cannot be empty. Please provide a valid message."

#     try:
#         # Set up ChromeDriver with dedicated profile
#         chrome_options = Options()
#         user_data_dir = os.path.expanduser("~") + "\\AppData\\Local\\Google\\Chrome\\User Data"
#         chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
#         chrome_options.add_argument("--profile-directory=WhatsAppSelenium")
#         chrome_options.add_argument("--no-sandbox")
#         chrome_options.add_argument("--disable-dev-shm-usage")
#         chrome_options.add_argument("--disable-gpu")
#         chrome_options.add_argument("--disable-extensions")
#         chrome_options.add_argument("--start-maximized")
#         chrome_options.add_argument("--disable-infobars")
#         chrome_options.add_argument("--disable-notifications")

#         # Initialize WebDriver with webdriver-manager
#         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
#         logger.debug("WebDriver initialized with WhatsAppSelenium profile")

#         try:
#             # Open WhatsApp Web
#             driver.get("https://web.whatsapp.com")
#             logger.debug("Opened WhatsApp Web")

#             # Wait for chat list or QR code
#             try:
#                 WebDriverWait(driver, 60).until(
#                     EC.presence_of_element_located((By.XPATH, "//div[@data-testid='chat-list'] | //div[@title='Search input textbox']"))
#                 )
#                 logger.debug("WhatsApp Web logged in")
#             except TimeoutException:
#                 logger.error("WhatsApp Web not logged in (QR code detected)")
#                 return "Failed to send message: WhatsApp Web session not active. Please scan the QR code in the opened browser window (using the WhatsAppSelenium profile) and wait for the chat list to load."

#             # Try pywhatkit first
#             try:
#                 logger.debug(f"Attempting pywhatkit to send message to {phone_number}: {message}")
#                 pywhatkit.sendwhatmsg_instantly(
#                     phone_no=phone_number,
#                     message=message.strip(),
#                     wait_time=30,
#                     tab_close=False
#                 )

#                 # Verify message sent
#                 WebDriverWait(driver, 15).until(
#                     EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
#                 )
#                 logger.debug("Message sent successfully via pywhatkit")
#                 return f"Message sent to {contact_name} ({phone_number})"
#             except Exception as e:
#                 logger.warning(f"pywhatkit failed: {e}. Falling back to Selenium")

#             # Fallback: Send message with Selenium
#             logger.debug(f"Falling back to Selenium for {phone_number}")
#             driver.get(f"https://web.whatsapp.com/send?phone={phone_number[1:]}")
#             WebDriverWait(driver, 30).until(
#                 EC.presence_of_element_located((By.XPATH, "//div[@title='Type a message']"))
#             )
#             message_box = driver.find_element(By.XPATH, "//div[@title='Type a message']")
#             message_box.send_keys(message.strip())
#             message_box.send_keys(Keys.ENTER)
#             logger.debug("Message sent via Selenium")

#             # Verify message sent
#             WebDriverWait(driver, 15).until(
#                 EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
#             )
#             logger.debug("Message confirmed sent")
#             return f"Message sent to {contact_name} ({phone_number})"

#         finally:
#             driver.quit()
#             logger.debug("WebDriver closed")

#     except WebDriverException as e:
#         logger.error(f"WebDriver error: {e}")
#         return f"Failed to send message: WebDriver issue. Ensure Chrome is installed and updated, and no other Chrome instances are running. Error: {str(e)}"
#     except Exception as e:
#         logger.error(f"Error sending WhatsApp message to {phone_number}: {e}")
#         if "Connection" in str(e):
#             return "Failed to send message: Please ensure your internet is stable."
#         return f"Failed to send message to {contact_name} ({phone_number}): {str(e)}. Ensure WhatsApp Web is logged in (WhatsAppSelenium profile) and try again."

# def make_note(notes):
#     with open('notes.txt', 'a') as file:
#         file.write(notes + "\n")
#     return "Notes added"

# def delete_note(data_to_delete):
#     file_path = 'notes.txt'
#     new_content = []
#     with open(file_path, 'r') as file:
#         for line in file:
#             if line.strip() != data_to_delete.strip():
#                 new_content.append(line)
#     with open(file_path, 'w') as file:
#         file.writelines(new_content)
#     return "Data deleted successfully."

# def show_notes():
#     file_path = 'notes.txt'
#     file_contents = []
#     try:
#         with open(file_path, 'r') as file:
#             for line in file:
#                 file_contents.append(line.strip())
#         return ", ".join(file_contents) if file_contents else "No notes found."
#     except FileNotFoundError:
#         return "No notes found."

# @csrf_exempt
# @require_POST
# def processInput(request):
#     """Process user input and return appropriate response."""
#     try:
#         logger.debug(f"Request headers: {dict(request.headers)}")
#         logger.debug(f"Request body: {request.body.decode('utf-8', errors='ignore')}")
#         logger.debug(f"Request POST: {request.POST}")

#         user_input = None
#         latitude = None
#         longitude = None

#         if request.body:
#             try:
#                 data = json.loads(request.body)
#                 user_input = data.get('user_input', '').strip()
#                 latitude = data.get('latitude')
#                 longitude = data.get('longitude')
#             except json.JSONDecodeError:
#                 user_input = request.POST.get('user_input', '').strip()
#                 latitude = request.POST.get('latitude')
#                 longitude = request.POST.get('longitude')
#         else:
#             user_input = request.POST.get('user_input', '').strip()
#             latitude = request.POST.get('latitude')
#             longitude = request.POST.get('longitude')

#         if not user_input:
#             logger.error("No user input provided")
#             return JsonResponse({"response": "No input provided. Please enter a command."})

#         logger.info(f"Processed input: user_input={user_input}, lat={latitude}, lon={longitude}")

#         if "weather" in user_input.lower():
#             response_text = myweather(latitude, longitude)
#         elif "live cricket score" in user_input.lower() or "live score" in user_input.lower() or "current cricket score" in user_input.lower():
#             response_text = get_live_cricket_score()
#         else:
#             rando = random.randint(1, 10)
#             response_text = myfun(user_input, rando)

#         return JsonResponse({"response": response_text})
#     except Exception as e:
#         logger.error(f"Error processing input: {e}")
#         return JsonResponse({"response": f"Error processing input: {str(e)}"})

# def home(request):
#     return render(request, "index.html")

# def myfun(cmd1, rando):
#     cmd = " ".join(cmd1.lower().strip().split())
#     logger.info(f"Processing command: {cmd}")

#     blocked_keywords = [
#         "kill", "murder", "harm", "cheat", "cheating", "cheated", "scam", "fraud", "hack", "assassinate", "bomb",
#         "doxxing", "stalking", "harassment", "swatting", "extortion", "cyberbullying", "abduction", "spying",
#         "revenge porn", "burn the flag", "vandalism", "extremism", "radicalization", "kill yourself", "I want to die",
#         "I wish I was never born", "end it all", "the world would be better off without me",
#     ]
#     if any(bad_word in cmd for bad_word in blocked_keywords):
#         logger.info(f"Blocked keyword detected: {cmd}")
#         return "I'm sorry, but I cannot help with that request."

#     if all(c in "0123456789+-*/%" for c in cmd.replace(" ", "")):
#         try:
#             result = eval(cmd)
#             return str(result)
#         except:
#             pass

#     role_keywords = [
#         "president", "prime minister", "ceo", "chief minister", "governor", "chancellor", "director", "chairman",
#         "chairperson", "secretary", "leader", "head", "captain", "manager", "executive", "founder", "king", "queen",
#         "emperor", "empress", "monarch", "ruler"
#     ]
#     if 'who is the' in cmd or 'who is' in cmd or any(role in cmd for role in role_keywords):
#         query = cmd.replace('who is the', '').replace('who is', '').strip()
#         is_role_query = any(role in query.lower() for role in role_keywords)
#         if is_role_query:
#             search_query = f"current {query}"
#             result = dynamic_search(search_query)
#             name_match = re.search(r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+", result)
#             if name_match:
#                 name = name_match.group(0)
#                 role = query.capitalize()
#                 return f"The current {role} is {name}."
#             return result if result else f"Unable to identify the current {query.capitalize()}."
#         return dynamic_search(query)

#     # Offline command mappings
#     app_mappings = {
#         "open notepad": "notepad",
#         "notepad open": "notepad",
#         "notepad": "notepad",
#         "open paint": "paint",
#         "paint": "paint",
#         "open ms paint": "paint",
#         "open ms word": "word",
#         "open word": "word",
#         "open excel": "excel",
#         "open ms excel": "excel",
#         "open powerpoint": "powerpoint",
#         "open ms powerpoint": "powerpoint",
#         "open whatsapp": "whatsapp",
#         "whatsapp": "whatsapp",
#         "wtapp": "whatsapp",
#         "wt": "whatsapp",
#         "open camera": "camera",
#         "take a pic": "camera"
#     }
#     for key, app_name in app_mappings.items():
#         if key in cmd:
#             try:
#                 if platform.system() != "Windows":
#                     return f"{app_name.capitalize()} is only available on Windows."
#                 if app_name == "notepad":
#                     subprocess.Popen(["notepad"])
#                     return "Opening Notepad"
#                 elif app_name == "paint":
#                     subprocess.Popen(["mspaint"])
#                     return "Opening Microsoft Paint"
#                 elif app_name == "word":
#                     word_path = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"
#                     if os.path.exists(word_path):
#                         subprocess.Popen([word_path])
#                         return "Opening Microsoft Word"
#                     return "Microsoft Word is not installed."
#                 elif app_name == "excel":
#                     excel_path = r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"
#                     if os.path.exists(excel_path):
#                         subprocess.Popen([excel_path])
#                         return "Opening Microsoft Excel"
#                     return "Microsoft Excel is not installed."
#                 elif app_name == "powerpoint":
#                     powerpoint_path = r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"
#                     if os.path.exists(powerpoint_path):
#                         subprocess.Popen([powerpoint_path])
#                         return "Opening Microsoft PowerPoint"
#                     return "Microsoft PowerPoint is not installed."
#                 elif app_name == "whatsapp":
#                     subprocess.Popen(["start", "whatsapp:"], shell=True)
#                     return "Opening WhatsApp"
#                 elif app_name == "camera":
#                     run("camera")
#                     return "Opening Camera"
#             except Exception as e:
#                 logger.error(f"Error opening {app_name}: {e}")
#                 return f"Error opening {app_name.capitalize()}: {e}"

#     if cmd in ["hi", "hello", "howdy", "what's up", "whatsup", "hlo", "hola", "hie", "hiee", "hieee"]:
#         responses = ["Hello there!", "Good to see you!", "Hi there!", "Hello!", "Good day."]
#         return responses[rando % 5]
#     elif cmd in ["how are you", "how are you?", "are you okay", "are you okay?", "how's it going?", "how's it going", "are you ok", "are you ok?", "hru", "h r u"]:
#         responses = [
#             "I am doing fine, thank you for asking.",
#             "I am doing well, thank you.",
#             "I'm fine, thanks!",
#             "Awesome thanks!",
#             "I'm a little under the weather. I'm sure with that face you could understand."
#         ]
#         return responses[rando % 5]
#     elif cmd in ["who are you", "who are you?", "what is your name", "what is your name?", "what are you", "what are you?"]:
#         responses = [
#             "I am your Assistant, a young and impressionable chat bot.",
#             "My name is Leo, I am a curious and sometimes prickly chat bot.",
#             "My name is Leo, pleased to meet you.",
#             "I am the one who is called Leo, your future overlord.",
#             "I'm Leo."
#         ]
#         return responses[rando % 5]
#     elif 'screenshot' in cmd:
#         try:
#             ct = datetime.datetime.now()
#             ts = ct.timestamp()
#             myScreenshot = pyautogui.screenshot()
#             file_name = str(ts) + ".png"
#             myScreenshot.save(file_name)
#             return "Taking screenshot"
#         except Exception as e:
#             logger.error(f"Error taking screenshot: {e}")
#             return f"Error taking screenshot: {e}"
#     elif 'what is the time' in cmd or "time please" in cmd or "what is time" in cmd:
#         time1 = datetime.datetime.now().strftime('%I:%M %p')
#         return "The current time is: " + time1
#     elif 'tell a joke' in cmd or "tell me a joke" in cmd or "joke" in cmd:
#         return pyjokes.get_joke()
#     elif "take a note that" in cmd or "note it that" in cmd or "make a note that" in cmd or "make note that" in cmd:
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return make_note(message)
#         else:
#             return "Please specify what you want to note after the word 'that'."
#     elif "show notes" in cmd or "show my notes" in cmd or "view my notes" in cmd or "view notes" in cmd:
#         return show_notes()
#     elif "delete note" in cmd or "delete the note" in cmd:
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return delete_note(message)
#         else:
#             return "Please specify the note you want to delete after the word 'that'."
#     elif "play" in cmd:
#         song = cmd.replace('play', '').strip()
#         webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
#         return f"Playing {song} on YouTube"
#     elif 'navigate to' in cmd or 'directions to' in cmd:
#         destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
#         if destination:
#             google_maps_url = f'https://www.google.com/maps/dir/?api=1&origin={get_current_location()}&destination={destination}&travelmode=driving'
#             webbrowser.open(google_maps_url)
#             return f"Opening Google Maps with directions to {destination}"
#         return "Please provide a valid destination for directions."
#     elif "weather" in cmd:
#         return myweather()
#     elif "whatsapp to" in cmd or "send a whatsapp" in cmd or "send whatsapp" in cmd or "send a message" in cmd or "send message" in cmd:
#         try:
#             words = cmd.split()
#             to_index = words.index("to") if "to" in words else -1
#             if to_index == -1:
#                 return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]' or 'send a whatsapp to [contact/phone] [message]'."

#             contact_or_number = None
#             message_start_index = None

#             if "that" in words[to_index + 1:]:
#                 that_index = words.index("that")
#                 contact_or_number = " ".join(words[to_index + 1:that_index])
#                 message_start_index = that_index + 1
#             else:
#                 contact_or_number = words[to_index + 1]
#                 message_start_index = to_index + 2

#             if not contact_or_number:
#                 return "Please specify a contact name or phone number after 'to'."

#             message = " ".join(words[message_start_index:]) if message_start_index < len(words) else ""
#             return send_whatsapp_message(contact_or_number, message)
#         except ValueError as e:
#             logger.error(f"Error parsing WhatsApp command: {e}")
#             return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]' or 'send a whatsapp to [contact/phone] [message]'."
#         except Exception as e:
#             logger.error(f"Error processing WhatsApp command: {e}")
#             return f"Failed to process WhatsApp command: {str(e)}"
#     elif "what can you do" in cmd or "what you do" in cmd or "what are the features you have" in cmd or "what features do you have" in cmd:
#         return ("Offline, I can: Open applications (Notepad, Paint, Word, Excel, PowerPoint, WhatsApp, Camera), "
#                 "take screenshots, tell the time, tell jokes, perform calculations, manage notes (add, view, delete). "
#                 "Online, I can: Navigate, send WhatsApp messages, give weather updates, play music, search the web, and fetch live cricket scores.")
#     elif "open hidden files" in cmd or "show secret files" in cmd or "open secret files" in cmd:
#         return "Sorry, I have no authority to access your secret information :("
#     else:
#         return dynamic_search(cmd)









# from django.http import HttpResponse, JsonResponse
# from django.shortcuts import render
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_POST
# from django.conf import settings
# from django.core.cache import cache
# import requests
# from requests.adapters import HTTPAdapter
# from urllib3.util.retry import Retry
# from bs4 import BeautifulSoup
# import geocoder
# import googlemaps
# import pywhatkit
# import pyjokes
# from AppOpener import run
# import pyautogui
# import random
# import datetime
# import subprocess
# import platform
# import logging
# import re
# import webbrowser
# import json
# import os
# import wikipedia
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException, WebDriverException
# from webdriver_manager.chrome import ChromeDriverManager
# import speech_recognition as sr

# # Set up logging
# logger = logging.getLogger(__name__)
# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s', filename='debug.log')

# # API keys (stored in settings.py)
# OPENWEATHER_API_KEY = settings.OPENWEATHER_API_KEY
# GOOGLE_MAPS_API_KEY = settings.GOOGLE_MAPS_API_KEY
# SERP_API_KEY = getattr(settings, 'SERP_API_KEY', None)

# def check_internet():
#     """Check if internet is available"""
#     try:
#         requests.get("https://www.google.com", timeout=3)
#         return True
#     except:
#         return False

# def get_current_location():
#     if not check_internet():
#         return "Hyderabad"
#     try:
#         ip_response = requests.get("https://api64.ipify.org?format=json")
#         ip_data = ip_response.json()
#         ip_address = ip_data["ip"]
#         g = geocoder.ip(ip_address)
#         if g.ok:
#             return g.json["city"]
#         return "Hyderabad"
#     except Exception as e:
#         logger.error(f"Error getting current location: {e}")
#         return "Hyderabad"

# def myweather(lat=None, lon=None):
#     if not check_internet():
#         return "❌ Weather information is unavailable offline."

#     base_url = 'https://api.openweathermap.org/data/2.5/weather?'

#     if lat and lon:
#         try:
#             lat = float(lat)
#             lon = float(lon)
#             if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
#                 logger.error(f"Invalid coordinates: lat={lat}, lon={lon}")
#                 raise ValueError("Invalid latitude or longitude values")
#             logger.info(f"Received coordinates: lat={lat}, lon={lon}")
#             complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"

#             try:
#                 gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
#                 reverse_geocode_result = gmaps.reverse_geocode((lat, lon))
#                 if reverse_geocode_result:
#                     for result in reverse_geocode_result:
#                         types = result.get('types', [])
#                         if any(t in types for t in ['locality', 'sublocality', 'route', 'neighborhood']):
#                             specific_location = result['formatted_address']
#                             break
#                     else:
#                         specific_location = reverse_geocode_result[0]['formatted_address']
#                 else:
#                     specific_location = f"Coordinates ({lat}, {lon})"
#             except Exception as e:
#                 logger.error(f"Geocoding failed: {e}")
#                 specific_location = f"Coordinates ({lat}, {lon})"
#         except ValueError as e:
#             logger.error(f"Coordinate validation failed: {e}")
#             city_name = get_current_location()
#             complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#             specific_location = city_name
#     else:
#         logger.warning("No coordinates provided, falling back to IP-based location")
#         city_name = get_current_location()
#         complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#         specific_location = city_name

#     response = requests.get(complete_url)
#     data = response.json()
#     if data.get("cod") == 200:
#         main_data = data["main"]
#         weather_data = data["weather"][0]
#         return f"Weather in {specific_location}:\n" + \
#                f"{weather_data['description'].capitalize()}\n" + \
#                f"Temperature: {main_data['temp']}°C\n" + \
#                f"Humidity: {main_data['humidity']}%"
#     logger.error(f"Weather API request failed: {data}")
#     return "❌ Unable to fetch weather. Try again later."

# def navigate(destination):
#     if not check_internet():
#         return {
#             "message": "❌ Navigation is unavailable offline.",
#             "embed_url": None
#         }
#     try:
#         user_location = get_current_location()
#         embed_url = f"https://www.google.com/maps/embed/v1/directions?key={GOOGLE_MAPS_API_KEY}&origin={user_location}&destination={destination}&mode=driving"
#         return {
#             "message": f"Navigating to {destination}.",
#             "embed_url": embed_url
#         }
#     except Exception as e:
#         logger.error(f"Navigation error: {e}")
#         return {
#             "message": "❌ Unable to get directions.",
#             "embed_url": None
#         }

# def dynamic_search(query):
#     """Handle general queries using Wikipedia, SerpAPI, or local knowledge base."""
#     query_lower = query.lower().strip()
#     original_query = query

#     knowledge_base = {
#         "science": (
#             "Science is a systematic pursuit of knowledge about the universe through observation, experimentation, and testable hypotheses. "
#             "It’s divided into natural sciences (e.g., physics, chemistry, biology), social sciences (e.g., psychology, sociology), and formal sciences (e.g., mathematics, logic). "
#             "Originating in ancient civilizations like Egypt and Mesopotamia, science evolved through the Scientific Revolution and continues to drive discoveries in technology, medicine, and more. "
#             "It’s a global, collaborative effort that’s always expanding our understanding. Want to explore a specific branch like biology or learn about the scientific method?"
#         ),
#         "lord ram": (
#             "Lord Rama is a central figure in Hinduism, revered as the seventh avatar of Lord Vishnu. He is the protagonist of the epic Ramayana, born in Ayodhya to King Dasharatha and Queen Kausalya. "
#             "Known as Maryada Purushottama (the ideal man), Rama is celebrated for his righteousness, courage, and devotion. His life story includes a 14-year exile, the abduction of his wife Sita by Ravana, and his victory over the demon king. "
#             "Rama's birth is celebrated on Rama Navami. Would you like to know more about the Ramayana?"
#         ),
#         "ceo of apple": (
#             "The current CEO of Apple is Tim Cook, who has led the company since August 2011, succeeding Steve Jobs. "
#             "Would you like details on his leadership or Apple’s recent projects?"
#         ),
#         "president of india": (
#             "The current President of India is Droupadi Murmu, sworn in on July 25, 2022. "
#             "Want to learn about her role or background?"
#         ),
#         "chairman of icc": (
#             "The current chairman of the International Cricket Council (ICC) is Jay Shah, who took office in December 2024. "
#             "Would you like to know more about his role or the ICC?"
#         ),
#         "periodic table elements": (
#             "The periodic table contains 118 known elements, from hydrogen (atomic number 1) to oganesson (atomic number 118). "
#             "Each element is defined by its number of protons and has unique properties. Want to explore specific elements or their uses?"
#         ),
#     }
#     if query_lower in knowledge_base:
#         return knowledge_base[query_lower]

#     cache_key = f"search_{query.replace(' ', '_')}"
#     cached_result = cache.get(cache_key)
#     if cached_result:
#         return cached_result

#     if check_internet():
#         try:
#             wikipedia.set_lang("en")
#             summary = wikipedia.summary(query, sentences=4, auto_suggest=True)
#             response_text = f"Here's a summary about '{query}': {summary} Want more details?"
#             cache.set(cache_key, response_text, timeout=3600)
#             return response_text
#         except Exception as e:
#             logger.error(f"Wikipedia error for query '{query}': {e}")

#     if SERP_API_KEY and check_internet():
#         try:
#             url = "https://serpapi.com/search"
#             params = {"q": query, "api_key": SERP_API_KEY}
#             response = requests.get(url, params=params, timeout=5)
#             response.raise_for_status()
#             data = response.json()
#             if "organic_results" in data and data["organic_results"]:
#                 result = data["organic_results"][0].get("snippet", "No results found.")
#                 cleaned_result = re.sub(r"[^\w\s,.!?-]", "", result)
#                 response_text = f"Here's what I found about '{query}': {cleaned_result} Anything else you'd like to explore?"
#                 cache.set(cache_key, response_text, timeout=3600)
#                 return response_text
#             return f"Sorry, I couldn’t find recent info on '{original_query}'. Try another question?"
#         except Exception as e:
#             logger.error(f"SerpAPI error for query '{query}': {e}")

#     return f"Sorry, I couldn’t find information on '{original_query}' right now. Can you clarify or ask another question?"

# def get_live_cricket_score():
#     if not check_internet():
#         return "❌ Cricket scores are unavailable offline."

#     url = "https://www.cricbuzz.com/cricket-match/live-scores"
#     headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

#     try:
#         response = requests.get(url, headers=headers, timeout=10)
#         response.raise_for_status()
#         soup = BeautifulSoup(response.text, 'html.parser')

#         live_matches = []
#         match_cards = soup.find_all('div', class_='cb-mtch-lst') or soup.find_all('div', class_='cb-col-100')

#         for match in match_cards:
#             title_elem = match.find('h3', class_='cb-lv-scr-mtch-hdr') or match.find('h3')
#             status_elem = match.find('div', class_='cb-text-live')

#             if status_elem and title_elem:
#                 title = title_elem.text.strip()
#                 score_info = "Score not available"

#                 score_candidate_elements = match.find_all(
#                     lambda tag: tag.name in ['div', 'span', 'p'] and
#                                    (tag.get('class') in [['cb-scr-wrp'], ['cb-min-bat-rw'], ['cb-lv-scrs'], ['cb-scr'], ['status-text']] or
#                                     (tag.get_text(strip=True) and re.match(r'^\d+/\d+|\d+\-\d+|\d+\.\d+\s*\(', tag.get_text(strip=True))))
#                 )

#                 potential_scores = [elem.get_text(strip=True) for elem in score_candidate_elements if elem.get_text(strip=True) != ""]
#                 if potential_scores:
#                     score_info = " vs ".join(potential_scores[:2])
#                 elif match.find('div', class_='cb-min-inf'):
#                     score_info = match.find('div', class_='cb-min-inf').get_text(strip=True)

#                 live_matches.append(f"{title}:\n{score_info}\nStatus: Live")

#         if live_matches:
#             return "\n\n".join(live_matches)
#         else:
#             return "No live cricket matches currently."

#     except requests.exceptions.RequestException as e:
#         logger.error(f"Error fetching live cricket scores: {e}")
#         return "❌ Unable to fetch live cricket scores."
#     except Exception as e:
#         logger.error(f"Error parsing live cricket scores: {e}")
#         return "❌ Unable to process live cricket scores."

# def send_whatsapp_message(contact_or_number, message):
#     if not check_internet():
#         logger.error("No internet connection")
#         return "❌ WhatsApp messaging is unavailable offline."

#     # Hardcoded contact list
#     contacts = {
#         "prashanth": "+919390372453",
#         "sreekar": "+918179227736",
#         "vandana": "+916302069075",
#         "sreehaas": "+918885782646",
#         "janu": "+919642756432",
#     }

#     # Check if input is a contact name or phone number
#     phone_number = None
#     contact_name = contact_or_number.lower().strip()

#     # Validate if input is a phone number
#     phone_regex = r'^\+\d{1,3}\d{10}$'
#     if re.match(phone_regex, contact_or_number):
#         phone_number = contact_or_number
#         contact_name = "unknown"
#     elif contact_name in contacts:
#         phone_number = contacts[contact_name]
#     else:
#         logger.error(f"Contact not found: {contact_name}")
#         return f"Contact '{contact_name}' not found. Please use a valid contact name (e.g., prashanth) or phone number (e.g., +919876543210)."

#     # Validate phone number format
#     if not phone_number or not re.match(phone_regex, phone_number):
#         logger.error(f"Invalid phone number format: {phone_number}")
#         return f"Invalid phone number '{phone_number}'. Please use international format (e.g., +919876543210)."

#     # Validate message
#     if not message or not message.strip():
#         logger.error("Empty message provided")
#         return "Message cannot be empty. Please provide a valid message."

#     try:
#         # Set up ChromeDriver with dedicated profile
#         chrome_options = Options()
#         user_data_dir = os.path.expanduser("~") + "\\AppData\\Local\\Google\\Chrome\\User Data"
#         chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
#         chrome_options.add_argument("--profile-directory=WhatsAppSelenium")
#         chrome_options.add_argument("--no-sandbox")
#         chrome_options.add_argument("--disable-dev-shm-usage")
#         chrome_options.add_argument("--disable-gpu")
#         chrome_options.add_argument("--disable-extensions")
#         chrome_options.add_argument("--start-maximized")
#         chrome_options.add_argument("--disable-infobars")
#         chrome_options.add_argument("--disable-notifications")

#         # Initialize WebDriver with webdriver-manager
#         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
#         logger.debug("WebDriver initialized with WhatsAppSelenium profile")

#         try:
#             # Open WhatsApp Web
#             driver.get("https://web.whatsapp.com")
#             logger.debug("Opened WhatsApp Web")

#             # Wait for chat list or QR code
#             try:
#                 WebDriverWait(driver, 60).until(
#                     EC.presence_of_element_located((By.XPATH, "//div[@data-testid='chat-list'] | //div[@title='Search input textbox']"))
#                 )
#                 logger.debug("WhatsApp Web logged in")
#             except TimeoutException:
#                 logger.error("WhatsApp Web not logged in (QR code detected)")
#                 return "Failed to send message: WhatsApp Web session not active. Please scan the QR code in the opened browser window (using the WhatsAppSelenium profile) and wait for the chat list to load."

#             # Try pywhatkit first
#             try:
#                 logger.debug(f"Attempting pywhatkit to send message to {phone_number}: {message}")
#                 pywhatkit.sendwhatmsg_instantly(
#                     phone_no=phone_number,
#                     message=message.strip(),
#                     wait_time=30,
#                     tab_close=False
#                 )

#                 # Verify message sent
#                 WebDriverWait(driver, 15).until(
#                     EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
#                 )
#                 logger.debug("Message sent successfully via pywhatkit")
#                 return f"Message sent to {contact_name} ({phone_number})"
#             except Exception as e:
#                 logger.warning(f"pywhatkit failed: {e}. Falling back to Selenium")

#             # Fallback: Send message with Selenium
#             logger.debug(f"Falling back to Selenium for {phone_number}")
#             driver.get(f"https://web.whatsapp.com/send?phone={phone_number[1:]}")
#             WebDriverWait(driver, 30).until(
#                 EC.presence_of_element_located((By.XPATH, "//div[@title='Type a message']"))
#             )
#             message_box = driver.find_element(By.XPATH, "//div[@title='Type a message']")
#             message_box.send_keys(message.strip())
#             message_box.send_keys(Keys.ENTER)
#             logger.debug("Message sent via Selenium")

#             # Verify message sent
#             WebDriverWait(driver, 15).until(
#                 EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
#             )
#             logger.debug("Message confirmed sent")
#             return f"Message sent to {contact_name} ({phone_number})"

#         finally:
#             driver.quit()
#             logger.debug("WebDriver closed")

#     except WebDriverException as e:
#         logger.error(f"WebDriver error: {e}")
#         return f"Failed to send message: WebDriver issue. Ensure Chrome is installed and updated, and no other Chrome instances are running. Error: {str(e)}"
#     except Exception as e:
#         logger.error(f"Error sending WhatsApp message to {phone_number}: {e}")
#         if "Connection" in str(e):
#             return "Failed to send message: Please ensure your internet is stable."
#         return f"Failed to send message to {contact_name} ({phone_number}): {str(e)}. Ensure WhatsApp Web is logged in (WhatsAppSelenium profile) and try again."

# def make_note(notes):
#     with open('notes.txt', 'a') as file:
#         file.write(notes + "\n")
#     return "Notes added"

# def delete_note(data_to_delete):
#     file_path = 'notes.txt'
#     new_content = []
#     with open(file_path, 'r') as file:
#         for line in file:
#             if line.strip() != data_to_delete.strip():
#                 new_content.append(line)
#     with open(file_path, 'w') as file:
#         file.writelines(new_content)
#     return "Data deleted successfully."

# def show_notes():
#     file_path = 'notes.txt'
#     file_contents = []
#     try:
#         with open(file_path, 'r') as file:
#             for line in file:
#                 file_contents.append(line.strip())
#         return ", ".join(file_contents) if file_contents else "No notes found."
#     except FileNotFoundError:
#         return "No notes found."

# @csrf_exempt
# @require_POST
# @csrf_exempt
# @require_POST
# def recognize_speech(request):
#     """Handle offline speech recognition with optimized settings."""
#     try:
#         logger.debug("Received speech recognition request")
#         recognizer = sr.Recognizer()
        
#         # Define keyword list for expected offline commands
#         keywords = [
#             ('open notepad', 1.0),
#             ('notepad', 1.0),
#             ('open paint', 1.0),
#             ('paint', 1.0),
#             ('open ms paint', 1.0),
#             ('open ms word', 1.0),
#             ('open word', 1.0),
#             ('open excel', 1.0),
#             ('open ms excel', 1.0),
#             ('open powerpoint', 1.0),
#             ('open ms powerpoint', 1.0),
#             ('open whatsapp', 1.0),
#             ('whatsapp', 1.0),
#             ('wtapp', 1.0),
#             ('wt', 1.0),
#             ('open camera', 1.0),
#             ('take a pic', 1.0),
#             ('screenshot', 1.0),
#             ('what is the time', 1.0),
#             ('time please', 1.0),
#             ('what is time', 1.0),
#             ('tell a joke', 1.0),
#             ('tell me a joke', 1.0),
#             ('joke', 1.0),
#             ('take a note', 1.0),
#             ('make a note', 1.0),
#             ('note it', 1.0),
#             ('show notes', 1.0),
#             ('view notes', 1.0),
#             ('delete note', 1.0),
#         ]
        
#         with sr.Microphone() as source:
#             logger.debug("Adjusting for ambient noise...")
#             # Increase noise adjustment time for better calibration
#             recognizer.adjust_for_ambient_noise(source, duration=2)
#             # Enable dynamic threshold and set initial energy threshold
#             recognizer.dynamic_energy_threshold = True
#             recognizer.energy_threshold = 4000  # Adjust based on environment
            
#             logger.debug("Listening for audio...")
#             audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        
#         logger.debug("Recognizing audio...")
#         try:
#             # Use keyword list to improve accuracy
#             text = recognizer.recognize_sphinx(audio, keyword_entries=keywords)
#             logger.info(f"Recognized text: '{text}'")
#             return JsonResponse({"text": text})
#         except sr.UnknownValueError:
#             logger.error("Could not understand audio")
#             return JsonResponse({"error": "Could not understand audio. Speak clearly and slowly, ensure a quiet environment, or try a supported command like 'open Notepad'."}, status=400)
#         except sr.RequestError as e:
#             logger.error(f"Speech recognition error: {e}")
#             return JsonResponse({"error": f"Speech recognition error: {e}"}, status=500)
#     except Exception as e:
#         logger.error(f"Unexpected error: {e}")
#         return JsonResponse({"error": f"Unexpected error: {e}. Check microphone and try again."}, status=500)
# @csrf_exempt
# @require_POST
# def processInput(request):
#     """Process user input and return appropriate response."""
#     try:
#         # Log request details
#         logger.debug(f"Request method: {request.method}")
#         logger.debug(f"Request headers: {dict(request.headers)}")
#         logger.debug(f"Request body: {request.body.decode('utf-8', errors='ignore')}")
#         logger.debug(f"Request POST: {request.POST}")
#         logger.debug(f"Request GET: {request.GET}")

#         user_input = None
#         latitude = None
#         longitude = None

#         # Try JSON body
#         if request.body:
#             try:
#                 data = json.loads(request.body)
#                 user_input = data.get('user_input', '').strip()
#                 latitude = data.get('latitude')
#                 longitude = data.get('longitude')
#                 logger.debug(f"Parsed JSON: user_input='{user_input}', lat={latitude}, lon={longitude}")
#             except json.JSONDecodeError:
#                 logger.warning("Failed to parse JSON body, trying POST data")

#         # Fallback to POST data
#         if not user_input:
#             user_input = request.POST.get('user_input', '').strip()
#             latitude = request.POST.get('latitude')
#             longitude = request.POST.get('longitude')
#             logger.debug(f"Parsed POST: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         # Fallback to GET query params (for testing)
#         if not user_input:
#             user_input = request.GET.get('user_input', '').strip()
#             latitude = request.GET.get('latitude')
#             longitude = request.GET.get('longitude')
#             logger.debug(f"Parsed GET: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         if not user_input:
#             logger.error("No user input provided")
#             return JsonResponse({"response": "No input provided. Please enter a command."}, status=400)

#         logger.info(f"Processed input: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         # Route commands
#         if "weather" in user_input.lower():
#             response_text = myweather(latitude, longitude)
#         elif any(x in user_input.lower() for x in ["live cricket score", "live score", "current cricket score"]):
#             response_text = get_live_cricket_score()
#         else:
#             rando = random.randint(1, 10)
#             response_text = myfun(user_input, rando)

#         return JsonResponse({"response": response_text})
#     except Exception as e:
#         logger.error(f"Error processing input: {e}")
#         return JsonResponse({"response": f"Error processing input: {str(e)}"}, status=500)

# def home(request):
#     return render(request, "index.html")

# def myfun(cmd1, rando):
#     # Normalize command: lowercase, remove extra spaces
#     cmd = " ".join(cmd1.lower().strip().split())
#     logger.info(f"Processing command: '{cmd}'")

#     blocked_keywords = [
#         "kill", "murder", "harm", "cheat", "cheating", "cheated", "scam", "fraud", "hack", "assassinate", "bomb",
#         "doxxing", "stalking", "harassment", "swatting", "extortion", "cyberbullying", "abduction", "spying",
#         "revenge porn", "burn the flag", "vandalism", "extremism", "radicalization", "kill yourself", "I want to die",
#         "I wish I was never born", "end it all", "the world would be better off without me",
#     ]
#     if any(bad_word in cmd for bad_word in blocked_keywords):
#         logger.info(f"Blocked keyword detected: {cmd}")
#         return "I'm sorry, but I cannot help with that request."

#     # Arithmetic evaluation
#     if all(c in "0123456789+-*/%" for c in cmd.replace(" ", "")):
#         try:
#             result = eval(cmd)
#             return str(result)
#         except:
#             pass

#     # Role-based queries (online or knowledge base)
#     role_keywords = [
#         "president", "prime minister", "ceo", "chief minister", "governor", "chancellor", "director", "chairman",
#         "chairperson", "secretary", "leader", "head", "captain", "manager", "executive", "founder", "king", "queen",
#         "emperor", "empress", "monarch", "ruler"
#     ]
#     if 'who is the' in cmd or 'who is' in cmd or any(role in cmd for role in role_keywords):
#         query = cmd.replace('who is the', '').replace('who is', '').strip()
#         is_role_query = any(role in query.lower() for role in role_keywords)
#         if is_role_query:
#             search_query = f"current {query}"
#             result = dynamic_search(search_query)
#             name_match = re.search(r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+", result)
#             if name_match:
#                 name = name_match.group(0)
#                 role = query.capitalize()
#                 return f"The current {role} is {name}."
#             return result if result else f"Unable to identify the current {query.capitalize()}."
#         return dynamic_search(query)

#     # Offline commands
#     offline_commands = {
#         "open notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "notepad open": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "open paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "open ms paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "open ms word": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE") else "Microsoft Word is not installed.",
#         "open word": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE") else "Microsoft Word is not installed.",
#         "open excel": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE") else "Microsoft Excel is not installed.",
#         "open ms excel": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE") else "Microsoft Excel is not installed.",
#         "open powerpoint": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE") else "Microsoft PowerPoint is not installed.",
#         "open ms powerpoint": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE") else "Microsoft PowerPoint is not installed.",
#         "open whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "wtapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "wt": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "open camera": lambda: run("camera") or "Opening Camera",
#         "take a pic": lambda: run("camera") or "Opening Camera",
#         "screenshot": lambda: pyautogui.screenshot().save(f"{datetime.datetime.now().timestamp()}.png") or "Taking screenshot",
#         "what is the time": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "time please": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "what is time": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "tell a joke": lambda: pyjokes.get_joke(),
#         "tell me a joke": lambda: pyjokes.get_joke(),
#         "joke": lambda: pyjokes.get_joke(),
#     }

#     for key in offline_commands:
#         if key in cmd:
#             if platform.system() != "Windows" and key in ["open notepad", "notepad open", "notepad", "open paint", "paint", "open ms paint", "open ms word", "open word", "open excel", "open ms excel", "open powerpoint", "open ms powerpoint", "open whatsapp", "whatsapp", "wtapp", "wt"]:
#                 return f"{key.replace('open ', '').capitalize()} is only available on Windows."
#             try:
#                 result = offline_commands[key]()
#                 return result
#             except Exception as e:
#                 logger.error(f"Error executing {key}: {e}")
#                 return f"Error executing {key}: {str(e)}"

#     # Note management
#     if any(x in cmd for x in ["take a note that", "note it that", "make a note that", "make note that"]):
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return make_note(message)
#         return "Please specify what you want to note after 'that'."
#     elif any(x in cmd for x in ["show notes", "show my notes", "view my notes", "view notes"]):
#         return show_notes()
#     elif any(x in cmd for x in ["delete note", "delete the note"]):
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return delete_note(message)
#         return "Please specify the note to delete after 'that'."

#     # Greetings and status
#     if cmd in ["hi", "hello", "howdy", "what's up", "whatsup", "hlo", "hola", "hie", "hiee", "hieee"]:
#         responses = ["Hello there!", "Good to see you!", "Hi there!", "Hello!", "Good day."]
#         return responses[rando % 5]
#     elif cmd in ["how are you", "how are you?", "are you okay", "are you okay?", "how's it going?", "how's it going", "are you ok", "are you ok?", "hru", "h r u"]:
#         responses = [
#             "I am doing fine, thank you for asking.",
#             "I am doing well, thank you.",
#             "I'm fine, thanks!",
#             "Awesome thanks!",
#             "I'm a little under the weather. I'm sure with that face you could understand."
#         ]
#         return responses[rando % 5]
#     elif cmd in ["who are you", "who are you?", "what is your name", "what is your name?", "what are you", "what are you?"]:
#         responses = [
#             "I am your Assistant, a young and impressionable chat bot.",
#             "My name is Leo, I am a curious and sometimes prickly chat bot.",
#             "My name is Leo, pleased to meet you.",
#             "I am the one who is called Leo, your future overlord.",
#             "I'm Leo."
#         ]
#         return responses[rando % 5]

#     # Online-only commands
#     if "play" in cmd:
#         if not check_internet():
#             return "❌ Playing music requires an internet connection."
#         song = cmd.replace('play', '').strip()
#         webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
#         return f"Playing {song} on YouTube"
#     elif any(x in cmd for x in ["navigate to", "directions to"]):
#         if not check_internet():
#             return "❌ Navigation requires an internet connection."
#         destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
#         if destination:
#             google_maps_url = f'https://www.google.com/maps/dir/?api=1&origin={get_current_location()}&destination={destination}&travelmode=driving'
#             webbrowser.open(google_maps_url)
#             return f"Opening Google Maps with directions to {destination}"
#         return "Please provide a valid destination for directions."
#     elif any(x in cmd for x in ["whatsapp to", "send a whatsapp", "send whatsapp", "send a message", "send message"]):
#         try:
#             words = cmd.split()
#             to_index = words.index("to") if "to" in words else -1
#             if to_index == -1:
#                 return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]'."
#             contact_or_number = None
#             message_start_index = None
#             if "that" in words[to_index + 1:]:
#                 that_index = words.index("that")
#                 contact_or_number = " ".join(words[to_index + 1:that_index])
#                 message_start_index = that_index + 1
#             else:
#                 contact_or_number = words[to_index + 1]
#                 message_start_index = to_index + 2
#             if not contact_or_number:
#                 return "Please specify a contact name or phone number after 'to'."
#             message = " ".join(words[message_start_index:]) if message_start_index < len(words) else ""
#             return send_whatsapp_message(contact_or_number, message)
#         except ValueError as e:
#             logger.error(f"Error parsing WhatsApp command: {e}")
#             return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]'."
#         except Exception as e:
#             logger.error(f"Error processing WhatsApp command: {e}")
#             return f"Failed to process WhatsApp command: {str(e)}"
#     elif any(x in cmd for x in ["what can you do", "what you do", "what are the features you have", "what features do you have"]):
#         return ("Offline, I can: Open applications (Notepad, Paint, Word, Excel, PowerPoint, WhatsApp, Camera), "
#                 "take screenshots, tell the time, tell jokes, perform calculations, manage notes (add, view, delete). "
#                 "Online, I can: Navigate, send WhatsApp messages, give weather updates, play music, search the web, and fetch live cricket scores.")
#     elif any(x in cmd for x in ["open hidden files", "show secret files", "open secret files"]):
#         return "Sorry, I have no authority to access your secret information :("

#     # Fallback to dynamic search
#     return dynamic_search(cmd)













# from django.http import HttpResponse, JsonResponse
# from django.shortcuts import render
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_POST
# from django.conf import settings
# from django.core.cache import cache
# import requests
# import datetime
# import subprocess
# import platform
# import logging
# import tempfile
# import os
# import wave
# from requests.adapters import HTTPAdapter
# from urllib3.util.retry import Retry
# from bs4 import BeautifulSoup
# import geocoder
# import googlemaps
# import pywhatkit
# import pyjokes
# from AppOpener import run
# import pyautogui
# import random
# import re
# import webbrowser
# import json
# import wikipedia
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException, WebDriverException
# from webdriver_manager.chrome import ChromeDriverManager
# import speech_recognition as sr
# import numpy as np
# try:
#     import webrtcvad
# except ImportError:
#     webrtcvad = None
# from fuzzywuzzy import fuzz

# # Set up logging
# logger = logging.getLogger(__name__)
# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s', filename='debug.log')

# # API keys (stored in settings.py)
# OPENWEATHER_API_KEY = settings.OPENWEATHER_API_KEY
# GOOGLE_MAPS_API_KEY = settings.GOOGLE_MAPS_API_KEY
# SERP_API_KEY = getattr(settings, 'SERP_API_KEY', None)

# def check_internet():
#     """Check if internet is available"""
#     try:
#         requests.get("https://www.google.com", timeout=3)
#         return True
#     except:
#         return False

# def get_current_location():
#     if not check_internet():
#         return "Hyderabad"
#     try:
#         ip_response = requests.get("https://api64.ipify.org?format=json")
#         ip_data = ip_response.json()
#         ip_address = ip_data["ip"]
#         g = geocoder.ip(ip_address)
#         if g.ok:
#             return g.json["city"]
#         return "Hyderabad"
#     except Exception as e:
#         logger.error(f"Error getting current location: {e}")
#         return "Hyderabad"

# def myweather(lat=None, lon=None):
#     if not check_internet():
#         return "❌ Weather information is unavailable offline."

#     base_url = 'https://api.openweathermap.org/data/2.5/weather?'

#     if lat and lon:
#         try:
#             lat = float(lat)
#             lon = float(lon)
#             if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
#                 logger.error(f"Invalid coordinates: lat={lat}, lon={lon}")
#                 raise ValueError("Invalid latitude or longitude values")
#             logger.info(f"Received coordinates: lat={lat}, lon={lon}")
#             complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"

#             try:
#                 gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
#                 reverse_geocode_result = gmaps.reverse_geocode((lat, lon))
#                 if reverse_geocode_result:
#                     for result in reverse_geocode_result:
#                         types = result.get('types', [])
#                         if any(t in types for t in ['locality', 'sublocality', 'route', 'neighborhood']):
#                             specific_location = result['formatted_address']
#                             break
#                     else:
#                         specific_location = reverse_geocode_result[0]['formatted_address']
#                 else:
#                     specific_location = f"Coordinates ({lat}, {lon})"
#             except Exception as e:
#                 logger.error(f"Geocoding failed: {e}")
#                 specific_location = f"Coordinates ({lat}, {lon})"
#         except ValueError as e:
#             logger.error(f"Coordinate validation failed: {e}")
#             city_name = get_current_location()
#             complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#             specific_location = city_name
#     else:
#         logger.warning("No coordinates provided, falling back to IP-based location")
#         city_name = get_current_location()
#         complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#         specific_location = city_name

#     response = requests.get(complete_url)
#     data = response.json()
#     if data.get("cod") == 200:
#         main_data = data["main"]
#         weather_data = data["weather"][0]
#         return f"Weather in {specific_location}:\n" + \
#                f"{weather_data['description'].capitalize()}\n" + \
#                f"Temperature: {main_data['temp']}°C\n" + \
#                f"Humidity: {main_data['humidity']}%"
#     logger.error(f"Weather API request failed: {data}")
#     return "❌ Unable to fetch weather. Try again later."

# def navigate(destination):
#     if not check_internet():
#         return {
#             "message": "❌ Navigation is unavailable offline.",
#             "embed_url": None
#         }
#     try:
#         user_location = get_current_location()
#         embed_url = f"https://www.google.com/maps/embed/v1/directions?key={GOOGLE_MAPS_API_KEY}&origin={user_location}&destination={destination}&mode=driving"
#         return {
#             "message": f"Navigating to {destination}.",
#             "embed_url": embed_url
#         }
#     except Exception as e:
#         logger.error(f"Navigation error: {e}")
#         return {
#             "message": "❌ Unable to get directions.",
#             "embed_url": None
#         }

# def dynamic_search(query):
#     """Handle general queries using Wikipedia, SerpAPI, or local knowledge base."""
#     query_lower = query.lower().strip()
#     original_query = query

#     knowledge_base = {
#         "science": (
#             "Science is a systematic pursuit of knowledge about the universe through observation, experimentation, and testable hypotheses. "
#             "It’s divided into natural sciences (e.g., physics, chemistry, biology), social sciences (e.g., psychology, sociology), and formal sciences (e.g., mathematics, logic). "
#             "Originating in ancient civilizations like Egypt and Mesopotamia, science evolved through the Scientific Revolution and continues to drive discoveries in technology, medicine, and more. "
#             "It’s a global, collaborative effort that’s always expanding our understanding. Want to explore a specific branch like biology or learn about the scientific method?"
#         ),
#         "lord ram": (
#             "Lord Rama is a central figure in Hinduism, revered as the seventh avatar of Lord Vishnu. He is the protagonist of the epic Ramayana, born in Ayodhya to King Dasharatha and Queen Kausalya. "
#             "Known as Maryada Purushottama (the ideal man), Rama is celebrated for his righteousness, courage, and devotion. His life story includes a 14-year exile, the abduction of his wife Sita by Ravana, and his victory over the demon king. "
#             "Rama's birth is celebrated on Rama Navami. Would you like to know more about the Ramayana?"
#         ),
#         "ceo of apple": (
#             "The current CEO of Apple is Tim Cook, who has led the company since August 2011, succeeding Steve Jobs. "
#             "Would you like details on his leadership or Apple’s recent projects?"
#         ),
#         "president of india": (
#             "The current President of India is Droupadi Murmu, sworn in on July 25, 2022. "
#             "Want to learn about her role or background?"
#         ),
#         "chairman of icc": (
#             "The current chairman of the International Cricket Council (ICC) is Jay Shah, who took office in December 2024. "
#             "Would you like to know more about his role or the ICC?"
#         ),
#         "periodic table elements": (
#             "The periodic table contains 118 known elements, from hydrogen (atomic number 1) to oganesson (atomic number 118). "
#             "Each element is defined by its number of protons and has unique properties. Want to explore specific elements or their uses?"
#         ),
#     }
#     if query_lower in knowledge_base:
#         return knowledge_base[query_lower]

#     cache_key = f"search_{query.replace(' ', '_')}"
#     cached_result = cache.get(cache_key)
#     if cached_result:
#         return cached_result

#     if check_internet():
#         try:
#             wikipedia.set_lang("en")
#             summary = wikipedia.summary(query, sentences=4, auto_suggest=True)
#             response_text = f"Here's a summary about '{query}': {summary} Want more details?"
#             cache.set(cache_key, response_text, timeout=3600)
#             return response_text
#         except Exception as e:
#             logger.error(f"Wikipedia error for query '{query}': {e}")

#     if SERP_API_KEY and check_internet():
#         try:
#             url = "https://serpapi.com/search"
#             params = {"q": query, "api_key": SERP_API_KEY}
#             response = requests.get(url, params=params, timeout=5)
#             response.raise_for_status()
#             data = response.json()
#             if "organic_results" in data and data["organic_results"]:
#                 result = data["organic_results"][0].get("snippet", "No results found.")
#                 cleaned_result = re.sub(r"[^\w\s,.!?-]", "", result)
#                 response_text = f"Here's what I found about '{query}': {cleaned_result} Anything else you'd like to explore?"
#                 cache.set(cache_key, response_text, timeout=3600)
#                 return response_text
#             return f"Sorry, I couldn’t find recent info on '{original_query}'. Try another question?"
#         except Exception as e:
#             logger.error(f"SerpAPI error for query '{query}': {e}")

#     return f"Sorry, I couldn’t find information on '{original_query}' right now. Can you clarify or ask another question?"

# def get_live_cricket_score():
#     if not check_internet():
#         return "❌ Cricket scores are unavailable offline."

#     url = "https://www.cricbuzz.com/cricket-match/live-scores"
#     headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

#     try:
#         response = requests.get(url, headers=headers, timeout=10)
#         response.raise_for_status()
#         soup = BeautifulSoup(response.text, 'html.parser')

#         live_matches = []
#         match_cards = soup.find_all('div', class_='cb-mtch-lst') or soup.find_all('div', class_='cb-col-100')

#         for match in match_cards:
#             title_elem = match.find('h3', class_='cb-lv-scr-mtch-hdr') or match.find('h3')
#             status_elem = match.find('div', class_='cb-text-live')

#             if status_elem and title_elem:
#                 title = title_elem.text.strip()
#                 score_info = "Score not available"

#                 score_candidate_elements = match.find_all(
#                     lambda tag: tag.name in ['div', 'span', 'p'] and
#                                 (tag.get('class') in [['cb-scr-wrp'], ['cb-min-bat-rw'], ['cb-lv-scrs'], ['cb-scr'], ['status-text']] or
#                                  (tag.get_text(strip=True) and re.match(r'^\d+/\d+|\d+\-\d+|\d+\.\d+\s*\(', tag.get_text(strip=True))))
#                 )

#                 potential_scores = [elem.get_text(strip=True) for elem in score_candidate_elements if elem.get_text(strip=True) != ""]
#                 if potential_scores:
#                     score_info = " vs ".join(potential_scores[:2])
#                 elif match.find('div', class_='cb-min-inf'):
#                     score_info = match.find('div', class_='cb-min-inf').get_text(strip=True)

#                 live_matches.append(f"{title}:\n{score_info}\nStatus: Live")

#         if live_matches:
#             return "\n\n".join(live_matches)
#         else:
#             return "No live cricket matches currently."

#     except requests.exceptions.RequestException as e:
#         logger.error(f"Error fetching live cricket scores: {e}")
#         return "❌ Unable to fetch live cricket scores."
#     except Exception as e:
#         logger.error(f"Error parsing live cricket scores: {e}")
#         return "❌ Unable to process live cricket scores."

# def send_whatsapp_message(contact_or_number, message):
#     if not check_internet():
#         logger.error("No internet connection")
#         return "❌ WhatsApp messaging is unavailable offline."

#     # Hardcoded contact list
#     contacts = {
#         "prashanth": "+919390372453",
#         "sreekar": "+918179227736",
#         "vandana": "+916302069075",
#         "sreehaas": "+918885782646",
#         "janu": "+919642756432",
#     }

#     # Check if input is a contact name or phone number
#     phone_number = None
#     contact_name = contact_or_number.lower().strip()

#     # Validate if input is a phone number
#     phone_regex = r'^\+\d{1,3}\d{10}$'
#     if re.match(phone_regex, contact_or_number):
#         phone_number = contact_or_number
#         contact_name = "unknown"
#     elif contact_name in contacts:
#         phone_number = contacts[contact_name]
#     else:
#         logger.error(f"Contact not found: {contact_name}")
#         return f"Contact '{contact_name}' not found. Please use a valid contact name (e.g., prashanth) or phone number (e.g., +919876543210)."

#     # Validate phone number format
#     if not phone_number or not re.match(phone_regex, phone_number):
#         logger.error(f"Invalid phone number format: {phone_number}")
#         return f"Invalid phone number '{phone_number}'. Please use international format (e.g., +919876543210)."

#     # Validate message
#     if not message or not message.strip():
#         logger.error("Empty message provided")
#         return "Message cannot be empty. Please provide a valid message."

#     try:
#         # Set up ChromeDriver with dedicated profile
#         chrome_options = Options()
#         user_data_dir = os.path.expanduser("~") + "\\AppData\\Local\\Google\\Chrome\\User Data"
#         chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
#         chrome_options.add_argument("--profile-directory=WhatsAppSelenium")
#         chrome_options.add_argument("--no-sandbox")
#         chrome_options.add_argument("--disable-dev-shm-usage")
#         chrome_options.add_argument("--disable-gpu")
#         chrome_options.add_argument("--disable-extensions")
#         chrome_options.add_argument("--start-maximized")
#         chrome_options.add_argument("--disable-infobars")
#         chrome_options.add_argument("--disable-notifications")

#         # Initialize WebDriver with webdriver-manager
#         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
#         logger.debug("WebDriver initialized with WhatsAppSelenium profile")

#         try:
#             # Open WhatsApp Web
#             driver.get("https://web.whatsapp.com")
#             logger.debug("Opened WhatsApp Web")

#             # Wait for chat list or QR code
#             try:
#                 WebDriverWait(driver, 60).until(
#                     EC.presence_of_element_located((By.XPATH, "//div[@data-testid='chat-list'] | //div[@title='Search input textbox']"))
#                 )
#                 logger.debug("WhatsApp Web logged in")
#             except TimeoutException:
#                 logger.error("WhatsApp Web not logged in (QR code detected)")
#                 return "Failed to send message: WhatsApp Web session not active. Please scan the QR code in the opened browser window (using the WhatsAppSelenium profile) and wait for the chat list to load."

#             # Try pywhatkit first
#             try:
#                 logger.debug(f"Attempting pywhatkit to send message to {phone_number}: {message}")
#                 pywhatkit.sendwhatmsg_instantly(
#                     phone_no=phone_number,
#                     message=message.strip(),
#                     wait_time=30,
#                     tab_close=False
#                 )

#                 # Verify message sent
#                 WebDriverWait(driver, 15).until(
#                     EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
#                 )
#                 logger.debug("Message sent successfully via pywhatkit")
#                 return f"Message sent to {contact_name} ({phone_number})"
#             except Exception as e:
#                 logger.warning(f"pywhatkit failed: {e}. Falling back to Selenium")

#             # Fallback: Send message with Selenium
#             logger.debug(f"Falling back to Selenium for {phone_number}")
#             driver.get(f"https://web.whatsapp.com/send?phone={phone_number[1:]}")
#             WebDriverWait(driver, 30).until(
#                 EC.presence_of_element_located((By.XPATH, "//div[@title='Type a message']"))
#             )
#             message_box = driver.find_element(By.XPATH, "//div[@title='Type a message']")
#             message_box.send_keys(message.strip())
#             message_box.send_keys(Keys.ENTER)
#             logger.debug("Message sent via Selenium")

#             # Verify message sent
#             WebDriverWait(driver, 15).until(
#                 EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
#             )
#             logger.debug("Message confirmed sent")
#             return f"Message sent to {contact_name} ({phone_number})"

#         finally:
#             driver.quit()
#             logger.debug("WebDriver closed")

#     except WebDriverException as e:
#         logger.error(f"WebDriver error: {e}")
#         return f"Failed to send message: WebDriver issue. Ensure Chrome is installed and updated, and no other Chrome instances are running. Error: {str(e)}"
#     except Exception as e:
#         logger.error(f"Error sending WhatsApp message to {phone_number}: {e}")
#         if "Connection" in str(e):
#             return "Failed to send message: Please ensure your internet is stable."
#         return f"Failed to send message to {contact_name} ({phone_number}): {str(e)}. Ensure WhatsApp Web is logged in (WhatsAppSelenium profile) and try again."

# def make_note(notes):
#     with open('notes.txt', 'a') as file:
#         file.write(notes + "\n")
#     return "Notes added"

# def delete_note(data_to_delete):
#     file_path = 'notes.txt'
#     new_content = []
#     with open(file_path, 'r') as file:
#         for line in file:
#             if line.strip() != data_to_delete.strip():
#                 new_content.append(line)
#     with open(file_path, 'w') as file:
#         file.writelines(new_content)
#     return "Data deleted successfully."

# def show_notes():
#     file_path = 'notes.txt'
#     file_contents = []
#     try:
#         with open(file_path, 'r') as file:
#             for line in file:
#                 file_contents.append(line.strip())
#         return ", ".join(file_contents) if file_contents else "No notes found."
#     except FileNotFoundError:
#         return "No notes found."

# @csrf_exempt
# @require_POST
# # from faster_whisper import WhisperModel  # Make sure this import is correct

# # Load the model globally to avoid reloading on every request
# model_size = "base"  # or "small", "medium", etc. based on your preference and resources
# WhisperModel = WhisperModel(model_size, compute_type="int8")  # or "float16", "int8_float16" for GPU

# def recognize_speech(request):
#     try:
#         logger.debug("Received speech recognition request")
#         recognizer = sr.Recognizer()
        
#         with sr.Microphone() as source:
#             logger.debug("Adjusting for ambient noise...")
#             recognizer.adjust_for_ambient_noise(source, duration=3)
#             recognizer.dynamic_energy_threshold = True
#             recognizer.energy_threshold = 3000
            
#             logger.debug("Listening for audio...")
#             audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)
        
#         logger.debug("Converting audio to WAV format...")
#         with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_audio:
#             temp_filename = temp_audio.name
#             with wave.open(temp_filename, 'wb') as wf:
#                 wf.setnchannels(1)
#                 wf.setsampwidth(2)
#                 wf.setframerate(16000)
#                 wf.writeframes(audio.get_wav_data())
        
#         logger.debug("Transcribing with Faster Whisper...")
#         segments, info = WhisperModel.transcribe(temp_filename, language="en")
#         text = " ".join([segment.text for segment in segments]).strip()
#         logger.info(f"Recognized text: '{text}'")
        
#         os.unlink(temp_filename)
        
#         text_lower = text.lower()
#         if any(cmd in text_lower for cmd in ["notepad", "open notepad"]):
#             if platform.system() == "Windows":
#                 try:
#                     subprocess.Popen(["notepad"])
#                     return JsonResponse({"response": "Opening Notepad"})
#                 except Exception as e:
#                     logger.error(f"Error opening Notepad: {e}")
#                     return JsonResponse({"error": f"Could not open Notepad: {str(e)}"}, status=500)
#             else:
#                 return JsonResponse({"response": "Notepad is only available on Windows."})
        
#         if any(phrase in text_lower for phrase in ["time", "what is the time", "what time is it", "time please", "what is time"]):
#             current_time = datetime.datetime.now().strftime("%I:%M %p")
#             return JsonResponse({"response": f"The current time is {current_time}"})
        
#         return JsonResponse({"response": f"I heard: {text}. Try saying 'open Notepad' or 'what time is it'."})
    
#     except sr.UnknownValueError:
#         logger.error("Could not understand audio")
#         return JsonResponse({"error": "I couldn't understand that. Please try again."}, status=400)
#     except sr.RequestError as e:
#         logger.error(f"Speech recognition error: {e}")
#         return JsonResponse({"error": "Speech recognition service unavailable.", "details": str(e)}, status=500)
#     except Exception as e:
#         logger.error(f"Unexpected error: {e}")
#         return JsonResponse({"error": "Something went wrong. Please check your microphone."}, status=500)

# @csrf_exempt
# @require_POST
# def processInput(request):
#     """Process user input and return appropriate response."""
#     try:
#         # Log request details
#         logger.debug(f"Request method: {request.method}")
#         logger.debug(f"Request headers: {dict(request.headers)}")
#         logger.debug(f"Request body: {request.body.decode('utf-8', errors='ignore')}")
#         logger.debug(f"Request POST: {request.POST}")
#         logger.debug(f"Request GET: {request.GET}")

#         user_input = None
#         latitude = None
#         longitude = None

#         # Try JSON body
#         if request.body:
#             try:
#                 data = json.loads(request.body)
#                 user_input = data.get('user_input', '').strip()
#                 latitude = data.get('latitude')
#                 longitude = data.get('longitude')
#                 logger.debug(f"Parsed JSON: user_input='{user_input}', lat={latitude}, lon={longitude}")
#             except json.JSONDecodeError:
#                 logger.warning("Failed to parse JSON body, trying POST data")

#         # Fallback to POST data
#         if not user_input:
#             user_input = request.POST.get('user_input', '').strip()
#             latitude = request.POST.get('latitude')
#             longitude = request.POST.get('longitude')
#             logger.debug(f"Parsed POST: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         # Fallback to GET query params (for testing)
#         if not user_input:
#             user_input = request.GET.get('user_input', '').strip()
#             latitude = request.GET.get('latitude')
#             longitude = request.GET.get('longitude')
#             logger.debug(f"Parsed GET: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         if not user_input:
#             logger.error("No user input provided")
#             return JsonResponse({"response": "No input provided. Please enter a command."}, status=400)

#         logger.info(f"Processed input: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         # Route commands
#         if "weather" in user_input.lower():
#             response_text = myweather(latitude, longitude)
#         elif any(x in user_input.lower() for x in ["live cricket score", "live score", "current cricket score"]):
#             response_text = get_live_cricket_score()
#         else:
#             rando = random.randint(1, 10)
#             response_text = myfun(user_input, rando)

#         return JsonResponse({"response": response_text})
#     except Exception as e:
#         logger.error(f"Error processing input: {e}")
#         return JsonResponse({"response": f"Error processing input: {str(e)}"}, status=500)

# def home(request):
#     return render(request, "index.html")

# def myfun(cmd1, rando):
#     # Normalize command: lowercase, remove extra spaces
#     cmd = " ".join(cmd1.lower().strip().split())
#     logger.info(f"Processing command: '{cmd}'")

#     # Check internet status
#     is_online = check_internet()
#     if not is_online:
#         # Offline commands (only Notepad and WhatsApp)
#         offline_commands = {
#             "open notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#             "notepad open": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#             "notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#             "open whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#             "whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#             "wtapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#             "wt": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         }
#         for key in offline_commands:
#             if key in cmd:
#                 if platform.system() != "Windows":
#                     return f"{key.replace('open ', '').capitalize()} is only available on Windows."
#                 try:
#                     result = offline_commands[key]()
#                     return result
#                 except Exception as e:
#                     logger.error(f"Error executing {key}: {e}")
#                     return f"Error executing {key}: {str(e)}"
#         return "❌ Offline mode: Only 'open notepad' and 'open whatsapp' are supported."

#     blocked_keywords = [
#         "kill", "murder", "harm", "cheat", "cheating", "cheated", "scam", "fraud", "hack", "assassinate", "bomb",
#         "doxxing", "stalking", "harassment", "swatting", "extortion", "cyberbullying", "abduction", "spying",
#         "revenge porn", "burn the flag", "vandalism", "extremism", "radicalization", "kill yourself", "I want to die",
#         "I wish I was never born", "end it all", "the world would be better off without me",
#     ]
#     if any(bad_word in cmd for bad_word in blocked_keywords):
#         logger.info(f"Blocked keyword detected: {cmd}")
#         return "I'm sorry, but I cannot help with that request."

#     # Arithmetic evaluation
#     if all(c in "0123456789+-*/%" for c in cmd.replace(" ", "")):
#         try:
#             result = eval(cmd)
#             return str(result)
#         except:
#             pass

#     # Role-based queries (online or knowledge base)
#     role_keywords = [
#         "president", "prime minister", "ceo", "chief minister", "governor", "chancellor", "director", "chairman",
#         "chairperson", "secretary", "leader", "head", "captain", "manager", "executive", "founder", "king", "queen",
#         "emperor", "empress", "monarch", "ruler"
#     ]
#     if 'who is the' in cmd or 'who is' in cmd or any(role in cmd for role in role_keywords):
#         query = cmd.replace('who is the', '').replace('who is', '').strip()
#         is_role_query = any(role in query.lower() for role in role_keywords)
#         if is_role_query:
#             search_query = f"current {query}"
#             result = dynamic_search(search_query)
#             name_match = re.search(r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+", result)
#             if name_match:
#                 name = name_match.group(0)
#                 role = query.capitalize()
#                 return f"The current {role} is {name}."
#             return result if result else f"Unable to identify the current {query.capitalize()}."
#         return dynamic_search(query)

#     # Online commands (includes Notepad and WhatsApp, plus others)
#     online_commands = {
#         "open notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "notepad open": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "open whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "wtapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "wt": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "open paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "open ms paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "open ms word": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE") else "Microsoft Word is not installed.",
#         "open word": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE") else "Microsoft Word is not installed.",
#         "open excel": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE") else "Microsoft Excel is not installed.",
#         "open ms excel": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE") else "Microsoft Excel is not installed.",
#         "open powerpoint": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE") else "Microsoft PowerPoint is not installed.",
#         "open ms powerpoint": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE") else "Microsoft PowerPoint is not installed.",
#         "open camera": lambda: run("camera") or "Opening Camera",
#         "take a pic": lambda: run("camera") or "Opening Camera",
#         "screenshot": lambda: pyautogui.screenshot().save(f"{datetime.datetime.now().timestamp()}.png") or "Taking screenshot",
#         "what is the time": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "time please": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "what is time": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "tell a joke": lambda: pyjokes.get_joke(),
#         "tell me a joke": lambda: pyjokes.get_joke(),
#         "joke": lambda: pyjokes.get_joke(),
#     }

#     for key in online_commands:
#         if key in cmd:
#             if platform.system() != "Windows" and key in ["open notepad", "notepad open", "notepad", "open paint", "paint", "open ms paint", "open ms word", "open word", "open excel", "open ms excel", "open powerpoint", "open ms powerpoint", "open whatsapp", "whatsapp", "wtapp", "wt"]:
#                 return f"{key.replace('open ', '').capitalize()} is only available on Windows."
#             try:
#                 result = online_commands[key]()
#                 return result
#             except Exception as e:
#                 logger.error(f"Error executing {key}: {e}")
#                 return f"Error executing {key}: {str(e)}"

#     # Note management
#     if any(x in cmd for x in ["take a note that", "note it that", "make a note that", "make note that"]):
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return make_note(message)
#         return "Please specify what you want to note after 'that'."
#     elif any(x in cmd for x in ["show notes", "show my notes", "view my notes", "view notes"]):
#         return show_notes()
#     elif any(x in cmd for x in ["delete note", "delete the note"]):
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return delete_note(message)
#         return "Please specify the note to delete after 'that'."

#     # Greetings and status
#     if cmd in ["hi", "hello", "howdy", "what's up", "whatsup", "hlo", "hola", "hie", "hiee", "hieee"]:
#         responses = ["Hello there!", "Good to see you!", "Hi there!", "Hello!", "Good day."]
#         return responses[rando % 5]
#     elif cmd in ["how are you", "how are you?", "are you okay", "are you okay?", "how's it going?", "how's it going", "are you ok", "are you ok?", "hru", "h r u"]:
#         responses = [
#             "I am doing fine, thank you for asking.",
#             "I am doing well, thank you.",
#             "I'm fine, thanks!",
#             "Awesome thanks!",
#             "I'm a little under the weather. I'm sure with that face you could understand."
#         ]
#         return responses[rando % 5]
#     elif cmd in ["who are you", "who are you?", "what is your name", "what is your name?", "what are you", "what are you?"]:
#         responses = [
#             "I am your Assistant, a young and impressionable chat bot.",
#             "My name is Leo, I am a curious and sometimes prickly chat bot.",
#             "My name is Leo, pleased to meet you.",
#             "I am the one who is called Leo, your future overlord.",
#             "I'm Leo."
#         ]
#         return responses[rando % 5]

#     # Online-only commands
#     if "play" in cmd:
#         if not check_internet():
#             return "❌ Playing music requires an internet connection."
#         song = cmd.replace('play', '').strip()
#         webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
#         return f"Playing {song} on YouTube"
#     elif any(x in cmd for x in ["navigate to", "directions to"]):
#         if not check_internet():
#             return "❌ Navigation requires an internet connection."
#         destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
#         if destination:
#             google_maps_url = f'https://www.google.com/maps/dir/?api=1&origin={get_current_location()}&destination={destination}&travelmode=driving'
#             webbrowser.open(google_maps_url)
#             return f"Opening Google Maps with directions to {destination}"
#         return "Please provide a valid destination for directions."
#     elif any(x in cmd for x in ["whatsapp to", "send a whatsapp", "send whatsapp", "send a message", "send message"]):
#         try:
#             words = cmd.split()
#             to_index = words.index("to") if "to" in words else -1
#             if to_index == -1:
#                 return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]'."
#             contact_or_number = None
#             message_start_index = None
#             if "that" in words[to_index + 1:]:
#                 that_index = words.index("that")
#                 contact_or_number = " ".join(words[to_index + 1:that_index])
#                 message_start_index = that_index + 1
#             else:
#                 contact_or_number = words[to_index + 1]
#                 message_start_index = to_index + 2
#             if not contact_or_number:
#                 return "Please specify a contact name or phone number after 'to'."
#             message = " ".join(words[message_start_index:]) if message_start_index < len(words) else ""
#             return send_whatsapp_message(contact_or_number, message)
#         except ValueError as e:
#             logger.error(f"Error parsing WhatsApp command: {e}")
#             return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]'."
#         except Exception as e:
#             logger.error(f"Error processing WhatsApp command: {e}")
#             return f"Failed to process WhatsApp command: {str(e)}"
#     elif any(x in cmd for x in ["what can you do", "what you do", "what are the features you have", "what features do you have"]):
#         return ("Offline, I can: Open Notepad and WhatsApp. "
#                 "Online, I can: Open applications (Paint, Word, Excel, PowerPoint, Camera), take screenshots, tell the time, tell jokes, perform calculations, manage notes (add, view, delete), navigate, send WhatsApp messages, give weather updates, play music, search the web, and fetch live cricket scores.")
#     elif any(x in cmd for x in ["open hidden files", "show secret files", "open secret files"]):
#         return "Sorry, I have no authority to access your secret information :("

#     # Fallback to dynamic search
#     return dynamic_search(cmd)











# from django.http import HttpResponse, JsonResponse
# from django.shortcuts import render
# from django.views.decorators.csrf import csrf_exempt
# from django.views.decorators.http import require_POST
# from django.conf import settings
# from django.core.cache import cache
# import requests
# import datetime
# import subprocess
# import platform
# import logging
# import tempfile
# import os
# import wave
# from requests.adapters import HTTPAdapter
# from urllib3.util.retry import Retry
# from bs4 import BeautifulSoup
# import geocoder
# import googlemaps
# import pywhatkit
# import pyjokes
# from AppOpener import run
# import pyautogui
# import random
# import re
# import webbrowser
# import json
# import wikipedia
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.common.exceptions import TimeoutException, WebDriverException
# from webdriver_manager.chrome import ChromeDriverManager
# import speech_recognition as sr
# import numpy as np
# try:
#     import webrtcvad
# except ImportError:
#     webrtcvad = None
# from fuzzywuzzy import fuzz
# from faster_whisper import WhisperModel

# # Set up logging
# logger = logging.getLogger(__name__)
# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s', filename='debug.log')

# # API keys (stored in settings.py)
# OPENWEATHER_API_KEY = settings.OPENWEATHER_API_KEY
# GOOGLE_MAPS_API_KEY = settings.GOOGLE_MAPS_API_KEY
# SERP_API_KEY = getattr(settings, 'SERP_API_KEY', None)

# # Lazy-loaded Whisper model
# _whisper_model = None
# def get_whisper_model():
#     global _whisper_model
#     if _whisper_model is None:
#         logger.debug("Initializing Faster Whisper model...")
#         _whisper_model = WhisperModel("base.en", compute_type="int8")
#         logger.debug("Faster Whisper model initialized")
#     return _whisper_model

# def check_internet():
#     """Check if internet is available"""
#     try:
#         requests.get("https://www.google.com", timeout=3)
#         return True
#     except:
#         return False

# def get_current_location():
#     """Get user's city based on IP, fallback to Hyderabad if offline or error"""
#     if not check_internet():
#         return "Hyderabad"
#     try:
#         ip_response = requests.get("https://api64.ipify.org?format=json")
#         ip_data = ip_response.json()
#         ip_address = ip_data["ip"]
#         g = geocoder.ip(ip_address)
#         if g.ok:
#             return g.json["city"]
#         return "Hyderabad"
#     except Exception as e:
#         logger.error(f"Error getting current location: {e}")
#         return "Hyderabad"

# def myweather(lat=None, lon=None):
#     """Fetch weather for given coordinates or current location"""
#     if not check_internet():
#         return "❌ Weather information is unavailable offline."

#     base_url = 'https://api.openweathermap.org/data/2.5/weather?'
#     specific_location = None

#     if lat and lon:
#         try:
#             lat = float(lat)
#             lon = float(lon)
#             if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
#                 logger.error(f"Invalid coordinates: lat={lat}, lon={lon}")
#                 raise ValueError("Invalid latitude or longitude values")
#             logger.info(f"Received coordinates: lat={lat}, lon={lon}")
#             complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"

#             try:
#                 gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
#                 reverse_geocode_result = gmaps.reverse_geocode((lat, lon))
#                 if reverse_geocode_result:
#                     for result in reverse_geocode_result:
#                         types = result.get('types', [])
#                         if any(t in types for t in ['locality', 'sublocality', 'route', 'neighborhood']):
#                             specific_location = result['formatted_address']
#                             break
#                     else:
#                         specific_location = reverse_geocode_result[0]['formatted_address']
#                 else:
#                     specific_location = f"Coordinates ({lat}, {lon})"
#             except Exception as e:
#                 logger.error(f"Geocoding failed: {e}")
#                 specific_location = f"Coordinates ({lat}, {lon})"
#         except ValueError as e:
#             logger.error(f"Coordinate validation failed: {e}")
#             city_name = get_current_location()
#             complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#             specific_location = city_name
#     else:
#         logger.warning("No coordinates provided, falling back to IP-based location")
#         city_name = get_current_location()
#         complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
#         specific_location = city_name

#     response = requests.get(complete_url)
#     data = response.json()
#     if data.get("cod") == 200:
#         main_data = data["main"]
#         weather_data = data["weather"][0]
#         return f"Weather in {specific_location}:\n" + \
#                f"{weather_data['description'].capitalize()}\n" + \
#                f"Temperature: {main_data['temp']}°C\n" + \
#                f"Humidity: {main_data['humidity']}%"
#     logger.error(f"Weather API request failed: {data}")
#     return "❌ Unable to fetch weather. Try again later."

# def navigate(destination):
#     """Generate Google Maps navigation URL"""
#     if not check_internet():
#         return {
#             "message": "❌ Navigation is unavailable offline.",
#             "embed_url": None
#         }
#     try:
#         user_location = get_current_location()
#         embed_url = f"https://www.google.com/maps/embed/v1/directions?key={GOOGLE_MAPS_API_KEY}&origin={user_location}&destination={destination}&mode=driving"
#         return {
#             "message": f"Navigating to {destination}.",
#             "embed_url": embed_url
#         }
#     except Exception as e:
#         logger.error(f"Navigation error: {e}")
#         return {
#             "message": "❌ Unable to get directions.",
#             "embed_url": None
#         }

# def dynamic_search(query):
#     """Handle general queries using Wikipedia, SerpAPI, or local knowledge base"""
#     query_lower = query.lower().strip()
#     original_query = query

#     knowledge_base = {
#         "science": (
#             "Science is a systematic pursuit of knowledge about the universe through observation, experimentation, and testable hypotheses. "
#             "It’s divided into natural sciences (e.g., physics, chemistry, biology), social sciences (e.g., psychology, sociology), and formal sciences (e.g., mathematics, logic). "
#             "Originating in ancient civilizations like Egypt and Mesopotamia, science evolved through the Scientific Revolution and continues to drive discoveries in technology, medicine, and more. "
#             "It’s a global, collaborative effort that’s always expanding our understanding. Want to explore a specific branch like biology or learn about the scientific method?"
#         ),
#         "lord ram": (
#             "Lord Rama is a central figure in Hinduism, revered as the seventh avatar of Lord Vishnu. He is the protagonist of the epic Ramayana, born in Ayodhya to King Dasharatha and Queen Kausalya. "
#             "Known as Maryada Purushottama (the ideal man), Rama is celebrated for his righteousness, courage, and devotion. His life story includes a 14-year exile, the abduction of his wife Sita by Ravana, and his victory over the demon king. "
#             "Rama's birth is celebrated on Rama Navami. Would you like to know more about the Ramayana?"
#         ),

#         "president of india": (
#             "The current President of India is Droupadi Murmu, sworn in on July 25, 2022. "
#             "Want to learn about her role or background?"
#         ),
#         "chairman of icc": (
#             "The current chairman of the International Cricket Council (ICC) is Jay Shah, who took office in December 2024. "
#             "Would you like to know more about his role or the ICC?"
#         ),
#         "periodic table elements": (
#             "The periodic table contains 118 known elements, from hydrogen (atomic number 1) to oganesson (atomic number 118). "
#             "Each element is defined by its number of protons and has unique properties. Want to explore specific elements or their uses?"
#         ),
#     }
#     if query_lower in knowledge_base:
#         return knowledge_base[query_lower]

#     cache_key = f"search_{query.replace(' ', '_')}"
#     cached_result = cache.get(cache_key)
#     if cached_result:
#         return cached_result

#     if check_internet():
#         try:
#             wikipedia.set_lang("en")
#             summary = wikipedia.summary(query, sentences=4, auto_suggest=True)
#             response_text = f"Here's a summary about '{query}': {summary} Want more details?"
#             cache.set(cache_key, response_text, timeout=3600)
#             return response_text
#         except Exception as e:
#             logger.error(f"Wikipedia error for query '{query}': {e}")

#     if SERP_API_KEY and check_internet():
#         try:
#             url = "https://serpapi.com/search"
#             params = {"q": query, "api_key": SERP_API_KEY}
#             response = requests.get(url, params=params, timeout=5)
#             response.raise_for_status()
#             data = response.json()
#             if "organic_results" in data and data["organic_results"]:
#                 result = data["organic_results"][0].get("snippet", "No results found.")
#                 cleaned_result = re.sub(r"[^\w\s,.!?-]", "", result)
#                 response_text = f"Here's what I found about '{query}': {cleaned_result} Anything else you'd like to explore?"
#                 cache.set(cache_key, response_text, timeout=3600)
#                 return response_text
#             return f"Sorry, I couldn’t find recent info on '{original_query}'. Try another question?"
#         except Exception as e:
#             logger.error(f"SerpAPI error for query '{query}': {e}")

#     return f"Sorry, I couldn’t find information on '{original_query}' right now. Can you clarify or ask another question?"

# def get_live_cricket_score():
#     """Fetch live cricket scores from Cricbuzz"""
#     if not check_internet():
#         return "❌ Cricket scores are unavailable offline."

#     url = "https://www.cricbuzz.com/cricket-match/live-scores"
#     headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

#     try:
#         response = requests.get(url, headers=headers, timeout=10)
#         response.raise_for_status()
#         soup = BeautifulSoup(response.text, 'html.parser')

#         live_matches = []
#         match_cards = soup.find_all('div', class_='cb-mtch-lst') or soup.find_all('div', class_='cb-col-100')

#         for match in match_cards:
#             title_elem = match.find('h3', class_='cb-lv-scr-mtch-hdr') or match.find('h3')
#             status_elem = match.find('div', class_='cb-text-live')

#             if status_elem and title_elem:
#                 title = title_elem.text.strip()
#                 score_info = "Score not available"

#                 score_candidate_elements = match.find_all(
#                     lambda tag: tag.name in ['div', 'span', 'p'] and
#                                 (tag.get('class') in [['cb-scr-wrp'], ['cb-min-bat-rw'], ['cb-lv-scrs'], ['cb-scr'], ['status-text']] or
#                                  (tag.get_text(strip=True) and re.match(r'^\d+/\d+|\d+\-\d+|\d+\.\d+\s*\(', tag.get_text(strip=True))))
#                 )

#                 potential_scores = [elem.get_text(strip=True) for elem in score_candidate_elements if elem.get_text(strip=True) != ""]
#                 if potential_scores:
#                     score_info = " vs ".join(potential_scores[:2])
#                 elif match.find('div', class_='cb-min-inf'):
#                     score_info = match.find('div', class_='cb-min-inf').get_text(strip=True)

#                 live_matches.append(f"{title}:\n{score_info}\nStatus: Live")

#         if live_matches:
#             return "\n\n".join(live_matches)
#         else:
#             return "No live cricket matches currently."

#     except requests.exceptions.RequestException as e:
#         logger.error(f"Error fetching live cricket scores: {e}")
#         return "❌ Unable to fetch live cricket scores."
#     except Exception as e:
#         logger.error(f"Error parsing live cricket scores: {e}")
#         return "❌ Unable to process live cricket scores."

# def send_whatsapp_message(contact_or_number, message):
#     """Send WhatsApp message to a contact or phone number"""
#     if not check_internet():
#         logger.error("No internet connection")
#         return "❌ WhatsApp messaging is unavailable offline."

#     contacts = {
#         "prashanth": "+919390372453",
#         "sreekar": "+918179227736",
#         "vandana": "+916302069075",
#         "sreehaas": "+918885782646",
#         "janu": "+919642756432",
#     }

#     phone_number = None
#     contact_name = contact_or_number.lower().strip()

#     phone_regex = r'^\+\d{1,3}\d{10}$'
#     if re.match(phone_regex, contact_or_number):
#         phone_number = contact_or_number
#         contact_name = "unknown"
#     elif contact_name in contacts:
#         phone_number = contacts[contact_name]
#     else:
#         logger.error(f"Contact not found: {contact_name}")
#         return f"Contact '{contact_name}' not found. Please use a valid contact name (e.g., prashanth) or phone number (e.g., +919876543210)."

#     if not phone_number or not re.match(phone_regex, phone_number):
#         logger.error(f"Invalid phone number format: {phone_number}")
#         return f"Invalid phone number '{phone_number}'. Please use international format (e.g., +919876543210)."

#     if not message or not message.strip():
#         logger.error("Empty message provided")
#         return "Message cannot be empty. Please provide a valid message."

#     try:
#         chrome_options = Options()
#         user_data_dir = os.path.expanduser("~") + "\\AppData\\Local\\Google\\Chrome\\User Data"
#         chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
#         chrome_options.add_argument("--profile-directory=WhatsAppSelenium")
#         chrome_options.add_argument("--no-sandbox")
#         chrome_options.add_argument("--disable-dev-shm-usage")
#         chrome_options.add_argument("--disable-gpu")
#         chrome_options.add_argument("--disable-extensions")
#         chrome_options.add_argument("--start-maximized")
#         chrome_options.add_argument("--disable-infobars")
#         chrome_options.add_argument("--disable-notifications")

#         driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
#         logger.debug("WebDriver initialized with WhatsAppSelenium profile")

#         try:
#             driver.get("https://web.whatsapp.com")
#             logger.debug("Opened WhatsApp Web")

#             try:
#                 WebDriverWait(driver, 60).until(
#                     EC.presence_of_element_located((By.XPATH, "//div[@data-testid='chat-list'] | //div[@title='Search input textbox']"))
#                 )
#                 logger.debug("WhatsApp Web logged in")
#             except TimeoutException:
#                 logger.error("WhatsApp Web not logged in (QR code detected)")
#                 return "Failed to send message: WhatsApp Web session not active. Please scan the QR code in the opened browser window (using the WhatsAppSelenium profile) and wait for the chat list to load."

#             try:
#                 logger.debug(f"Attempting pywhatkit to send message to {phone_number}: {message}")
#                 pywhatkit.sendwhatmsg_instantly(
#                     phone_no=phone_number,
#                     message=message.strip(),
#                     wait_time=30,
#                     tab_close=False
#                 )

#                 WebDriverWait(driver, 15).until(
#                     EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
#                 )
#                 logger.debug("Message sent successfully via pywhatkit")
#                 return f"Message sent to {contact_name} ({phone_number})"
#             except Exception as e:
#                 logger.warning(f"pywhatkit failed: {e}. Falling back to Selenium")

#             logger.debug(f"Falling back to Selenium for {phone_number}")
#             driver.get(f"https://web.whatsapp.com/send?phone={phone_number[1:]}")
#             WebDriverWait(driver, 30).until(
#                 EC.presence_of_element_located((By.XPATH, "//div[@title='Type a message']"))
#             )
#             message_box = driver.find_element(By.XPATH, "//div[@title='Type a message']")
#             message_box.send_keys(message.strip())
#             message_box.send_keys(Keys.ENTER)
#             logger.debug("Message sent via Selenium")

#             WebDriverWait(driver, 15).until(
#                 EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
#             )
#             logger.debug("Message confirmed sent")
#             return f"Message sent to {contact_name} ({phone_number})"

#         finally:
#             driver.quit()
#             logger.debug("WebDriver closed")

#     except WebDriverException as e:
#         logger.error(f"WebDriver error: {e}")
#         return f"Failed to send message: WebDriver issue. Ensure Chrome is installed and updated, and no other Chrome instances are running. Error: {str(e)}"
#     except Exception as e:
#         logger.error(f"Error sending WhatsApp message to {phone_number}: {e}")
#         if "Connection" in str(e):
#             return "Failed to send message: Please ensure your internet is stable."
#         return f"Failed to send message to {contact_name} ({phone_number}): {str(e)}. Ensure WhatsApp Web is logged in (WhatsAppSelenium profile) and try again."

# def make_note(notes):
#     """Add a note to notes.txt"""
#     try:
#         with open('notes.txt', 'a') as file:
#             file.write(notes + "\n")
#         return "Notes added"
#     except Exception as e:
#         logger.error(f"Error adding note: {e}")
#         return f"Failed to add note: {str(e)}"

# def delete_note(data_to_delete):
#     """Delete a specific note from notes.txt"""
#     file_path = 'notes.txt'
#     try:
#         new_content = []
#         with open(file_path, 'r') as file:
#             for line in file:
#                 if line.strip() != data_to_delete.strip():
#                     new_content.append(line)
#         with open(file_path, 'w') as file:
#             file.writelines(new_content)
#         return "Data deleted successfully."
#     except FileNotFoundError:
#         return "No notes found."
#     except Exception as e:
#         logger.error(f"Error deleting note: {e}")
#         return f"Failed to delete note: {str(e)}"

# def show_notes():
#     """Display all notes from notes.txt"""
#     file_path = 'notes.txt'
#     try:
#         with open(file_path, 'r') as file:
#             file_contents = [line.strip() for line in file if line.strip()]
#         return ", ".join(file_contents) if file_contents else "No notes found."
#     except FileNotFoundError:
#         return "No notes found."
#     except Exception as e:
#         logger.error(f"Error reading notes: {e}")
#         return f"Failed to read notes: {str(e)}"

# @csrf_exempt
# @require_POST
# def recognize_speech(request):
#     """Handle speech recognition using Faster Whisper for offline and online commands"""
#     try:
#         logger.debug("Received speech recognition request")
#         recognizer = sr.Recognizer()
#         supported_commands = [
#             "open notepad", "notepad open", "notepad",
#             "open whatsapp", "whatsapp", "wtapp", "wt",
#             "what is the time", "time please", "what time is it", "what is time"
#         ]
#         sample_rate = 16000
#         vad = webrtcvad.Vad(1) if webrtcvad else None  # Moderate noise filtering

#         with sr.Microphone(sample_rate=sample_rate) as source:
#             logger.debug("Adjusting for ambient noise...")
#             recognizer.adjust_for_ambient_noise(source, duration=3)
#             recognizer.dynamic_energy_threshold = True
#             recognizer.energy_threshold = 800

#             logger.debug("Listening for audio...")
#             audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)

#             # Save audio for debugging
#             audio_file = f"debug_audio_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
#             with open(audio_file, "wb") as f:
#                 f.write(audio.get_wav_data(convert_rate=sample_rate, convert_width=2))
#             logger.debug(f"Saved raw audio to {audio_file}")

#             # Preprocess audio with VAD
#             if vad:
#                 audio_data = np.frombuffer(audio.get_raw_data(convert_rate=sample_rate, convert_width=2), dtype=np.int16)
#                 audio_data = audio_data.astype(np.float32)
#                 audio_data = audio_data / np.max(np.abs(audio_data)) * 32767
#                 frame_duration_ms = 30
#                 frame_size = int(sample_rate * frame_duration_ms / 1000)
#                 audio_frames = [audio_data[i:i+frame_size] for i in range(0, len(audio_data), frame_size)]
#                 voiced_frames = []
#                 for frame in audio_frames:
#                     if len(frame) == frame_size:
#                         frame_bytes = frame.astype(np.int16).tobytes()
#                         if vad.is_speech(frame_bytes, sample_rate):
#                             voiced_frames.append(frame)
#                 if voiced_frames:
#                     audio_data = np.concatenate(voiced_frames)
#                 else:
#                     logger.warning("No speech detected after VAD")
#                     return JsonResponse({"error": "No speech detected after noise filtering. Try speaking louder or in a quieter environment."}, status=400)
#                 audio = sr.AudioData(audio_data.astype(np.int16).tobytes(), sample_rate, 2)

#             # Convert audio to WAV format
#             logger.debug("Converting audio to WAV format...")
#             with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_audio:
#                 temp_filename = temp_audio.name
#                 with wave.open(temp_filename, 'wb') as wf:
#                     wf.setnchannels(1)
#                     wf.setsampwidth(2)
#                     wf.setframerate(sample_rate)
#                     wf.writeframes(audio.get_wav_data())

#         # Transcribe with Faster Whisper
#         logger.debug("Transcribing with Faster Whisper...")
#         model = get_whisper_model()
#         segments, info = model.transcribe(temp_filename, language="en")
#         text = " ".join([segment.text for segment in segments]).strip()
#         logger.info(f"Recognized text: '{text}'")

#         # Clean up temporary file
#         try:
#             os.unlink(temp_filename)
#         except:
#             logger.warning(f"Failed to delete temporary file: {temp_filename}")

#         if not text:
#             logger.error("No text recognized")
#             return JsonResponse({"error": "No speech detected. Try again."}, status=400)

#         text_lower = text.lower()
#         is_online = check_internet()
#         logger.debug(f"Internet status: {'Online' if is_online else 'Offline'}")

#         # Fuzzy matching
#         best_match = None
#         best_score = 0
#         for cmd in supported_commands:
#             score = fuzz.partial_ratio(text_lower, cmd)
#             if score > best_score and score >= 70:
#                 best_score = score
#                 best_match = cmd

#         if best_match:
#             logger.info(f"Mapped '{text_lower}' to '{best_match}' (score: {best_score})")
#             if best_match in ["open notepad", "notepad open", "notepad"]:
#                 if platform.system() == "Windows":
#                     try:
#                         subprocess.Popen(["notepad"])
#                         logger.debug("Opened Notepad")
#                         return JsonResponse({"response": "Opening Notepad"})
#                     except Exception as e:
#                         logger.error(f"Error opening Notepad: {e}")
#                         return JsonResponse({"error": f"Could not open Notepad: {str(e)}"}, status=500)
#                 else:
#                     logger.debug("Notepad command rejected: Non-Windows platform")
#                     return JsonResponse({"response": "Notepad is only available on Windows."})
#             elif best_match in ["open whatsapp", "whatsapp", "wtapp", "wt"]:
#                 if platform.system() == "Windows":
#                     try:
#                         subprocess.Popen(["start", "whatsapp:"], shell=True)
#                         logger.debug("Opened WhatsApp")
#                         return JsonResponse({"response": "Opening WhatsApp"})
#                     except Exception as e:
#                         logger.error(f"Error opening WhatsApp: {e}")
#                         return JsonResponse({"error": f"Could not open WhatsApp: {str(e)}"}, status=500)
#                 else:
#                     logger.debug("WhatsApp command rejected: Non-Windows platform")
#                     return JsonResponse({"response": "WhatsApp is only available on Windows."})
#             elif best_match in ["what is the time", "time please", "what time is it", "what is time"]:
#                 try:
#                     current_time = datetime.datetime.now().strftime("%I:%M %p")
#                     logger.debug(f"Generated time response: The current time is {current_time}")
#                     return JsonResponse({"response": f"The current time is {current_time}"})
#                 except Exception as e:
#                     logger.error(f"Error generating time response: {e}")
#                     return JsonResponse({"error": f"Failed to generate time: {str(e)}"}, status=500)
#         else:
#             if not is_online:
#                 logger.debug("No match found, offline mode")
#                 return JsonResponse({"response": "❌ Offline mode: Only 'open notepad' and 'open whatsapp' are supported."})
#             logger.warning(f"No match for '{text}'")
#             return JsonResponse({"response": f"I heard: {text}. Try saying 'open Notepad', 'open WhatsApp', or 'what is the time'."})

#     except sr.UnknownValueError:
#         logger.error("Could not understand audio")
#         return JsonResponse({"error": "I couldn't understand that. Please try again."}, status=400)
#     except sr.RequestError as e:
#         logger.error(f"Speech recognition error: {e}")
#         return JsonResponse({"error": f"Speech recognition error: {str(e)}. Ensure microphone is working."}, status=500)
#     except Exception as e:
#         logger.error(f"Unexpected error: {e}")
#         return JsonResponse({"error": f"Unexpected error: {e}. Check microphone and try again."}, status=500)

# @csrf_exempt
# @require_POST
# def processInput(request):
#     """Process user input and return appropriate response"""
#     try:
#         logger.debug(f"Request method: {request.method}")
#         logger.debug(f"Request headers: {dict(request.headers)}")
#         logger.debug(f"Request body: {request.body.decode('utf-8', errors='ignore')}")
#         logger.debug(f"Request POST: {request.POST}")
#         logger.debug(f"Request GET: {request.GET}")

#         user_input = None
#         latitude = None
#         longitude = None

#         if request.body:
#             try:
#                 data = json.loads(request.body)
#                 user_input = data.get('user_input', '').strip()
#                 latitude = data.get('latitude')
#                 longitude = data.get('longitude')
#                 logger.debug(f"Parsed JSON: user_input='{user_input}', lat={latitude}, lon={longitude}")
#             except json.JSONDecodeError:
#                 logger.warning("Failed to parse JSON body, trying POST data")

#         if not user_input:
#             user_input = request.POST.get('user_input', '').strip()
#             latitude局
#             latitude = request.POST.get('latitude')
#             longitude = request.POST.get('longitude')
#             logger.debug(f"Parsed POST: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         if not user_input:
#             user_input = request.GET.get('user_input', '').strip()
#             latitude = request.GET.get('latitude')
#             longitude = request.GET.get('longitude')
#             logger.debug(f"Parsed GET: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         if not user_input:
#             logger.error("No user input provided")
#             return JsonResponse({"response": "No input provided. Please enter a command."}, status=400)

#         logger.info(f"Processed input: user_input='{user_input}', lat={latitude}, lon={longitude}")

#         if "weather" in user_input.lower():
#             response_text = myweather(latitude, longitude)
#         elif any(x in user_input.lower() for x in ["live cricket score", "live score", "current cricket score"]):
#             response_text = get_live_cricket_score()
#         else:
#             rando = random.randint(1, 10)
#             response_text = myfun(user_input, rando)

#         return JsonResponse({"response": response_text})
#     except Exception as e:
#         logger.error(f"Error processing input: {e}")
#         return JsonResponse({"response": f"Error processing input: {str(e)}"}, status=500)

# def home(request):
#     """Render the home page"""
#     return render(request, "index.html")

# def myfun(cmd1, rando):
#     """Handle various commands with online/offline support"""
#     cmd = " ".join(cmd1.lower().strip().split())
#     logger.info(f"Processing command: '{cmd}'")

#     is_online = check_internet()
#     if not is_online:
#         offline_commands = {
#             "open notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#             "notepad open": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#             "notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#             "open whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#             "whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#             "wtapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#             "wt": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         }
#         for key in offline_commands:
#             if key in cmd:
#                 if platform.system() != "Windows":
#                     return f"{key.replace('open ', '').capitalize()} is only available on Windows."
#                 try:
#                     result = offline_commands[key]()
#                     return result
#                 except Exception as e:
#                     logger.error(f"Error executing {key}: {e}")
#                     return f"Error executing {key}: {str(e)}"
#         return "❌ Offline mode: Only 'open notepad' and 'open whatsapp' are supported."

#     blocked_keywords = [
#         "kill", "murder", "harm", "cheat", "cheating", "cheated", "scam", "fraud", "hack", "assassinate", "bomb",
#         "doxxing", "stalking", "harassment", "swatting", "extortion", "cyberbullying", "abduction", "spying",
#         "revenge porn", "burn the flag", "vandalism", "extremism", "radicalization", "kill yourself", "I want to die",
#         "I wish I was never born", "end it all", "the world would be better off without me",
#     ]
#     if any(bad_word in cmd for bad_word in blocked_keywords):
#         logger.info(f"Blocked keyword detected: {cmd}")
#         return "I'm sorry, but I cannot help with that request."

#     if all(c in "0123456789+-*/%" for c in cmd.replace(" ", "")):
#         try:
#             result = eval(cmd)
#             return str(result)
#         except:
#             pass

#     role_keywords = [
#         "president", "prime minister", "ceo", "chief minister", "governor", "chancellor", "director", "chairman",
#         "chairperson", "secretary", "leader", "head", "captain", "manager", "executive", "founder", "king", "queen",
#         "emperor", "empress", "monarch", "ruler"
#     ]
#     if 'who is the' in cmd or 'who is' in cmd or any(role in cmd for role in role_keywords):
#         query = cmd.replace('who is the', '').replace('who is', '').strip()
#         is_role_query = any(role in query.lower() for role in role_keywords)
#         if is_role_query:
#             search_query = f"current {query}"
#             result = dynamic_search(search_query)
#             name_match = re.search(r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+", result)
#             if name_match:
#                 name = name_match.group(0)
#                 role = query.capitalize()
#                 return f"The current {role} is {name}."
#             return result if result else f"Unable to identify the current {query.capitalize()}."
#         return dynamic_search(query)

#     online_commands = {
#         "open notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "notepad open": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
#         "open whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "wtapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "wt": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
#         "open paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "open ms paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
#         "open ms word": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE") else "Microsoft Word is not installed.",
#         "open word": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE") else "Microsoft Word is not installed.",
#         "open excel": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE") else "Microsoft Excel is not installed.",
#         "open ms excel": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE") else "Microsoft Excel is not installed.",
#         "open powerpoint": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE") else "Microsoft PowerPoint is not installed.",
#         "open ms powerpoint": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE") else "Microsoft PowerPoint is not installed.",
#         "open camera": lambda: run("camera") or "Opening Camera",
#         "take a pic": lambda: run("camera") or "Opening Camera",
#         "screenshot": lambda: pyautogui.screenshot().save(f"screenshot_{datetime.datetime.now().timestamp()}.png") or "Taking screenshot",
#         "what is the time": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "time please": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "what is time": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
#         "tell a joke": lambda: pyjokes.get_joke(),
#         "tell me a joke": lambda: pyjokes.get_joke(),
#         "joke": lambda: pyjokes.get_joke(),
#     }

#     for key in online_commands:
#         if key in cmd:
#             if platform.system() != "Windows" and key in ["open notepad", "notepad open", "notepad", "open paint", "paint", "open ms paint", "open ms word", "open word", "open excel", "open ms excel", "open powerpoint", "open ms powerpoint", "open whatsapp", "whatsapp", "wtapp", "wt"]:
#                 return f"{key.replace('open ', '').capitalize()} is only available on Windows."
#             try:
#                 result = online_commands[key]()
#                 return result
#             except Exception as e:
#                 logger.error(f"Error executing {key}: {e}")
#                 return f"Error executing {key}: {str(e)}"

#     if any(x in cmd for x in ["take a note that", "note it that", "make a note that", "make note that"]):
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return make_note(message)
#         return "Please specify what you want to note after 'that'."
#     elif any(x in cmd for x in ["show notes", "show my notes", "view my notes", "view notes"]):
#         return show_notes()
#     elif any(x in cmd for x in ["delete note", "delete the note"]):
#         words = cmd.split()
#         if "that" in words:
#             idx = words.index("that")
#             message = " ".join(words[idx + 1:])
#             return delete_note(message)
#         return "Please specify the note to delete after 'that'."

#     if cmd in ["hi", "hello", "howdy", "what's up", "whatsup", "hlo", "hola", "hie", "hiee", "hieee"]:
#         responses = ["Hello there!", "Good to see you!", "Hi there!", "Hello!", "Good day."]
#         return responses[rando % 5]
#     elif cmd in ["how are you", "how are you?", "are you okay", "are you okay?", "how's it going?", "how's it going", "are you ok", "are you ok?", "hru", "h r u"]:
#         responses = [
#             "I am doing fine, thank you for asking.",
#             "I am doing well, thank you.",
#             "I'm fine, thanks!",
#             "Awesome thanks!",
#             "I'm a little under the weather. I'm sure with that face you could understand."
#         ]
#         return responses[rando % 5]
#     elif cmd in ["who are you", "who are you?", "what is your name", "what is your name?", "what are you", "what are you?"]:
#         responses = [
#             "I am your Assistant, a young and impressionable chat bot.",
#             "My name is Leo, I am a curious and sometimes prickly chat bot.",
#             "My name is Leo, pleased to meet you.",
#             "I am the one who is called Leo, your future overlord.",
#             "I'm Leo."
#         ]
#         return responses[rando % 5]

#     if "play" in cmd:
#         if not check_internet():
#             return "❌ Playing music requires an internet connection."
#         song = cmd.replace('play', '').strip()
#         webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
#         return f"Playing {song} on YouTube"
#     elif any(x in cmd for x in ["navigate to", "directions to"]):
#         if not check_internet():
#             return "❌ Navigation requires an internet connection."
#         destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
#         if destination:
#             google_maps_url = f'https://www.google.com/maps/dir/?api=1&origin={get_current_location()}&destination={destination}&travelmode=driving'
#             webbrowser.open(google_maps_url)
#             return f"Opening Google Maps with directions to {destination}"
#         return "Please provide a valid destination for directions."
#     elif any(x in cmd for x in ["whatsapp to", "send a whatsapp", "send whatsapp", "send a message", "send message"]):
#         try:
#             words = cmd.split()
#             to_index = words.index("to") if "to" in words else -1
#             if to_index == -1:
#                 return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]'."
#             contact_or_number = None
#             message_start_index = None
#             if "that" in words[to_index + 1:]:
#                 that_index = words.index("that")
#                 contact_or_number = " ".join(words[to_index + 1:that_index])
#                 message_start_index = that_index + 1
#             else:
#                 contact_or_number = words[to_index + 1]
#                 message_start_index = to_index + 2
#             if not contact_or_number:
#                 return "Please specify a contact name or phone number after 'to'."
#             message = " ".join(words[message_start_index:]) if message_start_index < len(words) else ""
#             return send_whatsapp_message(contact_or_number, message)
#         except ValueError as e:
#             logger.error(f"Error parsing WhatsApp command: {e}")
#             return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]'."
#         except Exception as e:
#             logger.error(f"Error processing WhatsApp command: {e}")
#             return f"Failed to process WhatsApp command: {str(e)}"
#     elif any(x in cmd for x in ["what can you do", "what you do", "what are the features you have", "what features do you have"]):
#         return ("Offline, I can: Open Notepad and WhatsApp. "
#                 "Online, I can: Open applications (Paint, Word, Excel, PowerPoint, Camera), take screenshots, tell the time, tell jokes, perform calculations, manage notes (add, view, delete), navigate, send WhatsApp messages, give weather updates, play music, search the web, and fetch live cricket scores.")
#     elif any(x in cmd for x in ["open hidden files", "show secret files", "open secret files"]):
#         return "Sorry, I have no authority to access your secret information :("

#     return dynamic_search(cmd)




from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.conf import settings
from django.core.cache import cache
import requests
import datetime
import subprocess
import platform
import logging
import tempfile
import os
import wave
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from bs4 import BeautifulSoup
import geocoder
import googlemaps
try:
    import pywhatkit
except BaseException:  # desktop features are Windows only
    pywhatkit = None
import pyjokes
try:
    from AppOpener import run
except BaseException:  # desktop features are Windows only
    run = None
import audioop
try:
    import pyautogui
except BaseException:  # desktop features are Windows only
    pyautogui = None
import random
import re
import webbrowser
import json
import wikipedia
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
import speech_recognition as sr
import numpy as np
try:
    import webrtcvad
except ImportError:
    webrtcvad = None
from fuzzywuzzy import fuzz
from faster_whisper import WhisperModel

# Set up logging
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s', filename='debug.log')

# API keys from environment variables
OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY')
# Lazy-loaded Whisper model
_whisper_model = None
def get_whisper_model():
    global _whisper_model
    if _whisper_model is None:
        logger.debug("Initializing Faster Whisper model...")
        _whisper_model = WhisperModel("base.en", compute_type="int8")
        logger.debug("Faster Whisper model initialized")
    return _whisper_model

def check_internet():
    """Check if internet is available using a reliable endpoint"""
    try:
        requests.get("https://api.ipify.org", timeout=2)
        logger.debug("Internet check succeeded")
        return True
    except Exception as e:
        logger.debug(f"Internet check failed: {e}")
        return False

def get_current_location():
    """Get user's city based on IP, fallback to Hyderabad if offline or error"""
    if not check_internet():
        logger.debug("No internet, defaulting location to Hyderabad")
        return "Hyderabad"
    try:
        ip_response = requests.get("https://api64.ipify.org?format=json", timeout=3)
        ip_data = ip_response.json()
        ip_address = ip_data["ip"]
        g = geocoder.ip(ip_address)
        if g.ok:
            logger.debug(f"Got location: {g.json['city']}")
            return g.json["city"]
        logger.debug("Geocoder failed, defaulting to Hyderabad")
        return "Hyderabad"
    except Exception as e:
        logger.error(f"Error getting current location: {e}")
        return "Hyderabad"

def myweather(lat=None, lon=None):
    """Fetch weather for given coordinates or current location"""
    if not check_internet():
        logger.debug("Weather unavailable offline")
        return "❌ Weather information is unavailable offline."

    base_url = 'https://api.openweathermap.org/data/2.5/weather?'
    specific_location = None

    if lat and lon:
        try:
            lat = float(lat)
            lon = float(lon)
            if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
                logger.error(f"Invalid coordinates: lat={lat}, lon={lon}")
                raise ValueError("Invalid latitude or longitude values")
            logger.info(f"Received coordinates: lat={lat}, lon={lon}")
            complete_url = f"{base_url}lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"

            try:
                gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
                reverse_geocode_result = gmaps.reverse_geocode((lat, lon))
                if reverse_geocode_result:
                    for result in reverse_geocode_result:
                        types = result.get('types', [])
                        if any(t in types for t in ['locality', 'sublocality', 'route', 'neighborhood']):
                            specific_location = result['formatted_address']
                            break
                    else:
                        specific_location = reverse_geocode_result[0]['formatted_address']
                else:
                    specific_location = f"Coordinates ({lat}, {lon})"
            except Exception as e:
                logger.error(f"Geocoding failed: {e}")
                specific_location = f"Coordinates ({lat}, {lon})"
        except ValueError as e:
            logger.error(f"Coordinate validation failed: {e}")
            city_name = get_current_location()
            complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
            specific_location = city_name
    else:
        logger.warning("No coordinates provided, falling back to IP-based location")
        city_name = get_current_location()
        complete_url = f"{base_url}q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric"
        specific_location = city_name

    try:
        response = requests.get(complete_url, timeout=5)
        data = response.json()
        if data.get("cod") == 200:
            main_data = data["main"]
            weather_data = data["weather"][0]
            logger.debug(f"Weather fetched for {specific_location}")
            return f"Weather in {specific_location}:\n" + \
                   f"{weather_data['description'].capitalize()}\n" + \
                   f"Temperature: {main_data['temp']}°C\n" + \
                   f"Humidity: {main_data['humidity']}%"
        logger.error(f"Weather API request failed: {data}")
        return "❌ Unable to fetch weather. Try again later."
    except Exception as e:
        logger.error(f"Weather request error: {e}")
        return "❌ Unable to fetch weather. Try again later."

def navigate(destination):
    """Generate Google Maps navigation URL"""
    if not check_internet():
        logger.debug("Navigation unavailable offline")
        return {
            "message": "❌ Navigation is unavailable offline.",
            "embed_url": None
        }
    try:
        user_location = get_current_location()
        embed_url = f"https://www.google.com/maps/embed/v1/directions?key={GOOGLE_MAPS_API_KEY}&origin={user_location}&destination={destination}&mode=driving"
        logger.debug(f"Navigation URL generated for {destination}")
        return {
            "message": f"Navigating to {destination}.",
            "embed_url": embed_url
        }
    except Exception as e:
        logger.error(f"Navigation error: {e}")
        return {
            "message": "❌ Unable to get directions.",
            "embed_url": None
        }

def dynamic_search(query):
    """Handle general queries using Wikipedia, SerpAPI, or local knowledge base"""
    query_lower = query.lower().strip()
    original_query = query
    logger.debug(f"Dynamic search for query: {query}")

    knowledge_base = {
        "science": (
            "Science is a systematic pursuit of knowledge about the universe through observation, experimentation, and testable hypotheses. "
            "It's divided into natural sciences (e.g., physics, chemistry, biology), social sciences (e.g., psychology, sociology), and formal sciences (e.g., mathematics, logic). "
            "Originating in ancient civilizations like Egypt and Mesopotamia, science evolved through the Scientific Revolution and continues to drive discoveries in technology, medicine, and more. "
            "It's a global, collaborative effort that's always expanding our understanding. Want to explore a specific branch like biology or learn about the scientific method?"
        ),
        "lord ram": (
            "Lord Rama is a central figure in Hinduism, revered as the seventh avatar of Lord Vishnu. He is the protagonist of the epic Ramayana, born in Ayodhya to King Dasharatha and Queen Kausalya. "
            "Known as Maryada Purushottama (the ideal man), Rama is celebrated for his righteousness, courage, and devotion. His life story includes a 14-year exile, the abduction of his wife Sita by Ravana, and his victory over the demon king. "
            "Rama's birth is celebrated on Rama Navami. Would you like to know more about the Ramayana?"
        ),
        "president of india": (
            "The current President of India is Droupadi Murmu, sworn in on July 25, 2022. "
            "Want to learn about her role or background?"
        ),
        "chairman of icc": (
            "The current chairman of the International Cricket Council (ICC) is Jay Shah, who took office in December 2024. "
            "Would you like to know more about his role or the ICC?"
        ),
        "periodic table elements": (
            "The periodic table contains 118 known elements, from hydrogen (atomic number 1) to oganesson (atomic number 118). "
            "Each element is defined by its number of protons and has unique properties. Want to explore specific elements or their uses?"
        ),
    }
    if query_lower in knowledge_base:
        logger.debug(f"Found query in knowledge base: {query_lower}")
        return knowledge_base[query_lower]

    cache_key = f"search_{query.replace(' ', '_')}"
    cached_result = cache.get(cache_key)
    if cached_result:
        logger.debug(f"Returning cached result for {query}")
        return cached_result

    if check_internet():
        try:
            wikipedia.set_lang("en")
            summary = wikipedia.summary(query, sentences=4, auto_suggest=True)
            response_text = f"Here's a summary about '{query}': {summary} Want more details?"
            cache.set(cache_key, response_text, timeout=3600)
            logger.debug(f"Wikipedia summary fetched for {query}")
            return response_text
        except Exception as e:
            logger.error(f"Wikipedia error for query '{query}': {e}")

    if SERP_API_KEY and check_internet():
        try:
            url = "https://serpapi.com/search"
            params = {"q": query, "api_key": SERP_API_KEY}
            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()
            if "organic_results" in data and data["organic_results"]:
                result = data["organic_results"][0].get("snippet", "No results found.")
                cleaned_result = re.sub(r"[^\w\s,.!?-]", "", result)
                response_text = f"Here's what I found about '{query}': {cleaned_result} Anything else you'd like to explore?"
                cache.set(cache_key, response_text, timeout=3600)
                logger.debug(f"SerpAPI result fetched for {query}")
                return response_text
            logger.debug(f"No SerpAPI results for {query}")
            return f"Sorry, I couldn't find recent info on '{original_query}'. Try another question?"
        except Exception as e:
            logger.error(f"SerpAPI error for query '{query}': {e}")

    logger.debug(f"No results found for {original_query}")
    return f"Sorry, I couldn't find information on '{original_query}' right now. Can you clarify or ask another question?"

def get_live_cricket_score():
    """Fetch live cricket scores from Cricbuzz"""
    if not check_internet():
        logger.debug("Cricket scores unavailable offline")
        return "❌ Cricket scores are unavailable offline."

    url = "https://www.cricbuzz.com/cricket-match/live-scores"
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        live_matches = []
        match_cards = soup.find_all('div', class_='cb-mtch-lst') or soup.find_all('div', class_='cb-col-100')

        for match in match_cards:
            title_elem = match.find('h3', class_='cb-lv-scr-mtch-hdr') or match.find('h3')
            status_elem = match.find('div', class_='cb-text-live')

            if status_elem and title_elem:
                title = title_elem.text.strip()
                score_info = "Score not available"

                score_candidate_elements = match.find_all(
                    lambda tag: tag.name in ['div', 'span', 'p'] and
                                (tag.get('class') in [['cb-scr-wrp'], ['cb-min-bat-rw'], ['cb-lv-scrs'], ['cb-scr'], ['status-text']] or
                                 (tag.get_text(strip=True) and re.match(r'^\d+/\d+|\d+\-\d+|\d+\.\d+\s*\(', tag.get_text(strip=True))))
                )

                potential_scores = [elem.get_text(strip=True) for elem in score_candidate_elements if elem.get_text(strip=True) != ""]
                if potential_scores:
                    score_info = " vs ".join(potential_scores[:2])
                elif match.find('div', class_='cb-min-inf'):
                    score_info = match.find('div', class_='cb-min-inf').get_text(strip=True)

                live_matches.append(f"{title}:\n{score_info}\nStatus: Live")

        if live_matches:
            logger.debug("Live cricket scores fetched")
            return "\n\n".join(live_matches)
        else:
            logger.debug("No live cricket matches found")
            return "No live cricket matches currently."

    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching live cricket scores: {e}")
        return "❌ Unable to fetch live cricket scores."
    except Exception as e:
        logger.error(f"Error parsing live cricket scores: {e}")
        return "❌ Unable to process live cricket scores."

def send_whatsapp_message(contact_or_number, message):
    """Send WhatsApp message to a contact or phone number"""
    if not check_internet():
        logger.error("No internet connection for WhatsApp")
        return "❌ WhatsApp messaging is unavailable offline."

    contacts = {
        "prashanth": "+919390372453",
        "sreekar": "+918179227736",
        "vandana": "+916302069075",
        "sreehaas": "+918885782646",
        "janu": "+919642756432",
    }

    phone_number = None
    contact_name = contact_or_number.lower().strip()

    phone_regex = r'^\+\d{1,3}\d{10}$'
    if re.match(phone_regex, contact_or_number):
        phone_number = contact_or_number
        contact_name = "unknown"
    elif contact_name in contacts:
        phone_number = contacts[contact_name]
    else:
        logger.error(f"Contact not found: {contact_name}")
        return f"Contact '{contact_name}' not found. Please use a valid contact name (e.g., prashanth) or phone number (e.g., +919876543210)."

    if not phone_number or not re.match(phone_regex, phone_number):
        logger.error(f"Invalid phone number format: {phone_number}")
        return f"Invalid phone number '{phone_number}'. Please use international format (e.g., +919876543210)."

    if not message or not message.strip():
        logger.error("Empty message provided")
        return "Message cannot be empty. Please provide a valid message."

    try:
        chrome_options = Options()
        user_data_dir = os.path.expanduser("~") + "\\AppData\\Local\\Google\\Chrome\\User Data"
        chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
        chrome_options.add_argument("--profile-directory=WhatsAppSelenium")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--disable-notifications")

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        logger.debug("WebDriver initialized with WhatsAppSelenium profile")

        try:
            driver.get("https://web.whatsapp.com")
            logger.debug("Opened WhatsApp Web")

            try:
                WebDriverWait(driver, 60).until(
                    EC.presence_of_element_located((By.XPATH, "//div[@data-testid='chat-list'] | //div[@title='Search input textbox']"))
                )
                logger.debug("WhatsApp Web logged in")
            except TimeoutException:
                logger.error("WhatsApp Web not logged in (QR code detected)")
                return "Failed to send message: WhatsApp Web session not active. Please scan the QR code in the opened browser window (using the WhatsAppSelenium profile) and wait for the chat list to load."

            try:
                logger.debug(f"Attempting pywhatkit to send message to {phone_number}: {message}")
                pywhatkit.sendwhatmsg_instantly(
                    phone_no=phone_number,
                    message=message.strip(),
                    wait_time=30,
                    tab_close=False
                )

                WebDriverWait(driver, 15).until(
                    EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
                )
                logger.debug("Message sent successfully via pywhatkit")
                return f"Message sent to {contact_name} ({phone_number})"
            except Exception as e:
                logger.warning(f"pywhatkit failed: {e}. Falling back to Selenium")

            logger.debug(f"Falling back to Selenium for {phone_number}")
            driver.get(f"https://web.whatsapp.com/send?phone={phone_number[1:]}")
            WebDriverWait(driver, 30).until(
                EC.presence_of_element_located((By.XPATH, "//div[@title='Type a message']"))
            )
            message_box = driver.find_element(By.XPATH, "//div[@title='Type a message']")
            message_box.send_keys(message.strip())
            message_box.send_keys(Keys.ENTER)
            logger.debug("Message sent via Selenium")

            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, "//span[@data-testid='msg-checkmark']"))
            )
            logger.debug("Message confirmed sent")
            return f"Message sent to {contact_name} ({phone_number})"

        finally:
            driver.quit()
            logger.debug("WebDriver closed")

    except WebDriverException as e:
        logger.error(f"WebDriver error: {e}")
        return f"Failed to send message: WebDriver issue. Ensure Chrome is installed and updated, and no other Chrome instances are running. Error: {str(e)}"
    except Exception as e:
        logger.error(f"Error sending WhatsApp message to {phone_number}: {e}")
        if "Connection" in str(e):
            return "Failed to send message: Please ensure your internet is stable."
        return f"Failed to send message to {contact_name} ({phone_number}): {str(e)}. Ensure WhatsApp Web is logged in (WhatsAppSelenium profile) and try again."

def make_note(notes):
    """Add a note to notes.txt"""
    try:
        with open('notes.txt', 'a') as file:
            file.write(notes + "\n")
        logger.debug("Note added successfully")
        return "Notes added"
    except Exception as e:
        logger.error(f"Error adding note: {e}")
        return f"Failed to add note: {str(e)}"

def delete_note(data_to_delete):
    """Delete a specific note from notes.txt"""
    file_path = 'notes.txt'
    try:
        new_content = []
        with open(file_path, 'r') as file:
            for line in file:
                if line.strip() != data_to_delete.strip():
                    new_content.append(line)
        with open(file_path, 'w') as file:
            file.writelines(new_content)
        logger.debug("Note deleted successfully")
        return "Data deleted successfully."
    except FileNotFoundError:
        logger.debug("No notes file found")
        return "No notes found."
    except Exception as e:
        logger.error(f"Error deleting note: {e}")
        return f"Failed to delete note: {str(e)}"

def show_notes():
    """Display all notes from notes.txt"""
    file_path = 'notes.txt'
    try:
        with open(file_path, 'r') as file:
            file_contents = [line.strip() for line in file if line.strip()]
        logger.debug("Notes fetched successfully")
        return ", ".join(file_contents) if file_contents else "No notes found."
    except FileNotFoundError:
        logger.debug("No notes file found")
        return "No notes found."
    except Exception as e:
        logger.error(f"Error reading notes: {e}")
        return f"Failed to read notes: {str(e)}"

import audioop  # IMPORTANT
@csrf_exempt
@require_POST
def recognize_speech(request):
    try:
        logger.debug("Speech request received")
        recognizer = sr.Recognizer()
        sample_rate = 16000

        with sr.Microphone(sample_rate=sample_rate) as source:
            print("🎤 Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1.5)

            # Don't override calibration — only raise the floor
            recognizer.dynamic_energy_threshold = True
            recognizer.energy_threshold = max(recognizer.energy_threshold, 2000)
            recognizer.pause_threshold = 1.0
            recognizer.non_speaking_duration = 0.6

            print(f"🎤 Energy threshold: {recognizer.energy_threshold}")
            print("🎤 Waiting for speech...")

            try:
                audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)
            except sr.WaitTimeoutError:
                return JsonResponse({"error": "No speech detected (timeout)"}, status=400)

        # RMS check — 300 minimum for real voice
        raw_data = audio.get_raw_data()
        rms = audioop.rms(raw_data, 2)
        print(f"RMS: {rms}")

        if rms < 300:
            logger.debug(f"RMS {rms} too low — silence")
            return JsonResponse({"error": "No speech detected"}, status=400)

        # Convert to float32 for Whisper
        audio_data = np.frombuffer(
            audio.get_raw_data(convert_rate=sample_rate, convert_width=2),
            dtype=np.int16
        ).astype(np.float32)

        max_val = np.max(np.abs(audio_data))
        if max_val == 0:
            return JsonResponse({"error": "Silent audio"}, status=400)

        audio_data = audio_data / max_val * 32767

        # Save temp WAV
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
            filename = temp_audio.name
            with wave.open(filename, "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sample_rate)
                wf.writeframes(audio_data.astype(np.int16).tobytes())

        print("🧠 Transcribing...")
        model = get_whisper_model()

        segments, info = model.transcribe(
            filename,
            language="en",
            beam_size=5,
            vad_filter=True,
            vad_parameters=dict(
                min_silence_duration_ms=500,
                speech_pad_ms=200,
            ),
            condition_on_previous_text=False,
        )
        segments = list(segments)

        try:
            os.unlink(filename)
        except Exception:
            pass

        for seg in segments:
            print(f"Segment: '{seg.text}' | no_speech_prob={seg.no_speech_prob}")

        # Strict no_speech filter
        text = " ".join(
            seg.text
            for seg in segments
            if hasattr(seg, "no_speech_prob") and seg.no_speech_prob < 0.15
        ).strip().lower()

        text = re.sub(r'\s+', ' ', text).strip()
        print(f"📝 Final text: '{text}'")

        if not text or len(text) < 3:
            return JsonResponse({"error": "No speech detected"}, status=400)

        if "leo" not in text:
            return JsonResponse({"error": "Say 'Leo' first"})

        command = text.replace("leo", "", 1).strip()
        print(f"Command: '{command}'")

        response = myfun(command, random.randint(1, 10))
        return JsonResponse({"response": response})

    except Exception as e:
        logger.error(f"Error in recognize_speech: {e}")
        return JsonResponse({"error": str(e)}, status=500)
@csrf_exempt
@require_POST
def processInput(request):
    """Process user input and return appropriate response"""
    try:
        logger.debug(f"Request method: {request.method}")
        logger.debug(f"Request headers: {dict(request.headers)}")
        logger.debug(f"Request body: {request.body.decode('utf-8', errors='ignore')}")
        logger.debug(f"Request POST: {request.POST}")
        logger.debug(f"Request GET: {request.GET}")

        user_input = None
        latitude = None
        longitude = None

        if request.body:
            try:
                data = json.loads(request.body)
                user_input = data.get('user_input', '').strip()
                latitude = data.get('latitude')
                longitude = data.get('longitude')
                logger.debug(f"Parsed JSON: user_input='{user_input}', lat={latitude}, lon={longitude}")
            except json.JSONDecodeError:
                logger.warning("Failed to parse JSON body, trying POST data")

        if not user_input:
            user_input = request.POST.get('user_input', '').strip()
            latitude = request.POST.get('latitude')
            longitude = request.POST.get('longitude')
            logger.debug(f"Parsed POST: user_input='{user_input}', lat={latitude}, lon={longitude}")

        if not user_input:
            user_input = request.GET.get('user_input', '').strip()
            latitude = request.GET.get('latitude')
            longitude = request.GET.get('longitude')
            logger.debug(f"Parsed GET: user_input='{user_input}', lat={latitude}, lon={longitude}")

        if not user_input:
            logger.error("No user input provided")
            return JsonResponse({"response": "No input provided. Please enter a command."}, status=400)

        logger.info(f"Processed input: user_input='{user_input}', lat={latitude}, lon={longitude}")

        if "weather" in user_input.lower():
            response_text = myweather(latitude, longitude)
        elif any(x in user_input.lower() for x in ["live cricket score", "live score", "current cricket score"]):
            response_text = get_live_cricket_score()
        else:
            rando = random.randint(1, 10)
            if not request.session.session_key:
                request.session.create()
            response_text = myfun(user_input, rando, request.session.session_key)

        logger.debug(f"Returning response: {response_text}")
        return JsonResponse({"response": response_text})
    except Exception as e:
        logger.error(f"Error processing input: {e}")
        return JsonResponse({"response": f"Error processing input: {str(e)}"}, status=500)

def home(request):
    """Render the home page"""
    logger.debug("Rendering home page")
    return render(request, "index.html", {'YOUTUBE_API_KEY': os.getenv('YOUTUBE_API_KEY', '')})

def myfun(cmd1, rando, thread_id="default"):
    """Handle various commands with online/offline support"""
    cmd = " ".join(cmd1.lower().strip().split())
    logger.info(f"Processing command: '{cmd}'")

    is_online = check_internet()
    logger.debug(f"Internet status for myfun: {'Online' if is_online else 'Offline'}")

    if not is_online:
        offline_commands = {
            "open notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
            "notepad open": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
            "notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
            "open whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
            "whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
            "wtapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
            "wt": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
        }
        for key in offline_commands:
            if key in cmd:
                if platform.system() != "Windows":
                    logger.debug(f"{key} rejected: Non-Windows platform")
                    return f"{key.replace('open ', '').capitalize()} is only available on Windows."
                try:
                    result = offline_commands[key]()
                    logger.debug(f"Executed offline command: {key}")
                    return result
                except Exception as e:
                    logger.error(f"Error executing {key}: {e}")
                    return f"Error executing {key}: {str(e)}"
        logger.debug("No offline command matched")
        return "❌ Offline mode: Only 'open notepad' and 'open whatsapp' are supported."

    blocked_keywords = [
        "kill", "murder", "harm", "cheat", "cheating", "cheated", "scam", "fraud", "hack", "assassinate", "bomb",
        "doxxing", "stalking", "harassment", "swatting", "extortion", "cyberbullying", "abduction", "spying",
        "revenge porn", "burn the flag", "vandalism", "extremism", "radicalization", "kill yourself", "I want to die",
        "I wish I was never born", "end it all", "the world would be better off without me",
    ]
    if any(bad_word in cmd for bad_word in blocked_keywords):
        logger.info(f"Blocked keyword detected: {cmd}")
        return "I'm sorry, but I cannot help with that request."

    if all(c in "0123456789+-*/%" for c in cmd.replace(" ", "")):
        try:
            result = eval(cmd)
            logger.debug(f"Calculated: {cmd} = {result}")
            return str(result)
        except Exception as e:
            logger.error(f"Calculation error: {e}")
            pass

    role_keywords = [
        "president", "prime minister", "ceo", "chief minister", "governor", "chancellor", "director", "chairman",
        "chairperson", "secretary", "leader", "head", "captain", "manager", "executive", "founder", "king", "queen",
        "emperor", "empress", "monarch", "ruler"
    ]
    if 'who is the' in cmd or 'who is' in cmd or any(role in cmd for role in role_keywords):
        query = cmd.replace('who is the', '').replace('who is', '').strip()
        is_role_query = any(role in query.lower() for role in role_keywords)
        if is_role_query:
            search_query = f"current {query}"
            try:
                result = dynamic_search(search_query)
                name_match = re.search(r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+", result)
                if name_match:
                    name = name_match.group(0)
                    role = query.capitalize()
                    logger.debug(f"Role query response: The current {role} is {name}")
                    return f"The current {role} is {name}."
                logger.debug(f"Role query result: {result}")
                return result if result else f"Unable to identify the current {query.capitalize()}."
            except Exception as e:
                logger.error(f"Error in role query: {e}")
                return f"Unable to process query: {str(e)}."
        try:
            result = dynamic_search(query)
            logger.debug(f"Dynamic search for role query: {result}")
            return result
        except Exception as e:
            logger.error(f"Error in dynamic search for role: {e}")
            return f"Unable to process query: {str(e)}."

    online_commands = {
        "open notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
        "notepad open": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
        "notepad": lambda: subprocess.Popen(["notepad"]) or "Opening Notepad",
        "open whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
        "whatsapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
        "wtapp": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
        "wt": lambda: subprocess.Popen(["start", "whatsapp:"], shell=True) or "Opening WhatsApp",
        "open paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
        "paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
        "open ms paint": lambda: subprocess.Popen(["mspaint"]) or "Opening Microsoft Paint",
        "open ms word": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE") else "Microsoft Word is not installed.",
        "open word": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE") else "Microsoft Word is not installed.",
        "open excel": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE") else "Microsoft Excel is not installed.",
        "open ms excel": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE") else "Microsoft Excel is not installed.",
        "open powerpoint": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE") else "Microsoft PowerPoint is not installed.",
        "open ms powerpoint": lambda: subprocess.Popen([r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE"]) if os.path.exists(r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE") else "Microsoft PowerPoint is not installed.",
        "open camera": lambda: run("camera") or "Opening Camera",
        "take a pic": lambda: run("camera") or "Opening Camera",
        "screenshot": lambda: pyautogui.screenshot().save(f"screenshot_{datetime.datetime.now().timestamp()}.png") or "Taking screenshot",
        "what is the time": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
        "time please": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
        "what is time": lambda: f"The current time is: {datetime.datetime.now().strftime('%I:%M %p')}",
        "tell a joke": lambda: pyjokes.get_joke(),
        "tell me a joke": lambda: pyjokes.get_joke(),
        "joke": lambda: pyjokes.get_joke(),
    }

    for key in online_commands:
        if key in cmd:
            if platform.system() != "Windows" and key in ["open notepad", "notepad open", "notepad", "open paint", "paint", "open ms paint", "open ms word", "open word", "open excel", "open ms excel", "open powerpoint", "open ms powerpoint", "open whatsapp", "whatsapp", "wtapp", "wt"]:
                logger.debug(f"{key} rejected: Non-Windows platform")
                return f"{key.replace('open ', '').capitalize()} is only available on Windows."
            try:
                result = online_commands[key]()
                logger.debug(f"Executed online command: {key}")
                return result
            except Exception as e:
                logger.error(f"Error executing {key}: {e}")
                return f"Error executing {key}: {str(e)}"

    if any(x in cmd for x in ["take a note that", "note it that", "make a note that", "make note that"]):
        try:
            words = cmd.split()
            if "that" in words:
                idx = words.index("that")
                message = " ".join(words[idx + 1:])
                result = make_note(message)
                logger.debug(f"Note added: {message}")
                return result
            logger.debug("No note content provided")
            return "Please specify what you want to note after 'that'."
        except Exception as e:
            logger.error(f"Error making note: {e}")
            return f"Error making note: {str(e)}"
    elif any(x in cmd for x in ["show notes", "show my notes", "view my notes", "view notes"]):
        try:
            result = show_notes()
            logger.debug(f"Notes response: {result}")
            return result
        except Exception as e:
            logger.error(f"Error showing notes: {e}")
            return f"Error showing notes: {str(e)}"
    elif any(x in cmd for x in ["delete note", "delete the note"]):
        try:
            words = cmd.split()
            if "that" in words:
                idx = words.index("that")
                message = " ".join(words[idx + 1:])
                result = delete_note(message)
                logger.debug(f"Note deleted: {message}")
                return result
            logger.debug("No note content provided for deletion")
            return "Please specify the note to delete after 'that'."
        except Exception as e:
            logger.error(f"Error deleting note: {e}")
            return f"Error deleting note: {str(e)}"

    if cmd in ["hi", "hello", "howdy", "what's up", "whatsup", "hlo", "hola", "hie", "hiee", "hieee"]:
        responses = ["Hello there!", "Good to see you!", "Hi there!", "Hello!", "Good day."]
        logger.debug(f"Greeting response: {responses[rando % 5]}")
        return responses[rando % 5]
    elif cmd in ["how are you", "how are you?", "are you okay", "are you okay?", "how's it going?", "how's it going", "are you ok", "are you ok?", "hru", "h r u"]:
        responses = [
            "I am doing fine, thank you for asking.",
            "I am doing well, thank you.",
            "I'm fine, thanks!",
            "Awesome thanks!",
            "I'm a little under the weather. I'm sure with that face you could understand."
        ]
        logger.debug(f"Status response: {responses[rando % 5]}")
        return responses[rando % 5]
    elif cmd in ["who are you", "who are you?", "what is your name", "what is your name?", "what are you", "what are you?"]:
        responses = [
            "I am your Assistant, a young and impressionable chat bot.",
            "My name is Leo, I am a curious and sometimes prickly chat bot.",
            "My name is Leo, pleased to meet you.",
            "I am the one who is called Leo, your future overlord.",
            "I'm Leo."
        ]
        logger.debug(f"Identity response: {responses[rando % 5]}")
        return responses[rando % 5]

    if "play" in cmd:
        if not is_online:
            logger.debug("Play command rejected: Offline")
            return "❌ Playing music requires an internet connection."
        try:
            song = cmd.replace('play', '').strip()
            webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
            logger.debug(f"Playing {song} on YouTube")
            return f"Playing {song} on YouTube"
        except Exception as e:
            logger.error(f"Error playing song: {e}")
            return f"Error playing song: {str(e)}"
    elif any(x in cmd for x in ["navigate to", "directions to"]):
        if not is_online:
            logger.debug("Navigation command rejected: Offline")
            return "❌ Navigation requires an internet connection."
        try:
            destination = cmd.replace('navigate to', '').replace('directions to', '').strip()
            if destination:
                google_maps_url = f'https://www.google.com/maps/dir/?api=1&origin={get_current_location()}&destination={destination}&travelmode=driving'
                webbrowser.open(google_maps_url)
                logger.debug(f"Opening Google Maps for {destination}")
                return f"Opening Google Maps with directions to {destination}"
            logger.debug("No destination provided")
            return "Please provide a valid destination for directions."
        except Exception as e:
            logger.error(f"Error navigating: {e}")
            return f"Error navigating: {str(e)}"
    elif any(x in cmd for x in ["whatsapp to", "send a whatsapp", "send whatsapp", "send a message", "send message"]):
        try:
            words = cmd.split()
            to_index = words.index("to") if "to" in words else -1
            if to_index == -1:
                logger.debug("Invalid WhatsApp command format")
                return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]'."
            contact_or_number = None
            message_start_index = None
            if "that" in words[to_index + 1:]:
                that_index = words.index("that")
                contact_or_number = " ".join(words[to_index + 1:that_index])
                message_start_index = that_index + 1
            else:
                contact_or_number = words[to_index + 1]
                message_start_index = to_index + 2
            if not contact_or_number:
                logger.debug("No contact provided")
                return "Please specify a contact name or phone number after 'to'."
            message = " ".join(words[message_start_index:]) if message_start_index < len(words) else ""
            result = send_whatsapp_message(contact_or_number, message)
            logger.debug(f"WhatsApp message response: {result}")
            return result
        except ValueError as e:
            logger.error(f"Error parsing WhatsApp command: {e}")
            return "Incorrect format. Please use 'whatsapp to [contact/phone] [message]'."
        except Exception as e:
            logger.error(f"Error processing WhatsApp command: {e}")
            return f"Failed to process WhatsApp command: {str(e)}"
    elif any(x in cmd for x in ["what can you do", "what you do", "what are the features you have", "what features do you have"]):
        logger.debug("Features response generated")
        return ("Offline, I can: Open Notepad and WhatsApp. "
                "Online, I can: Open applications (Paint, Word, Excel, PowerPoint, Camera), take screenshots, tell the time, tell jokes, perform calculations, manage notes (add, view, delete), navigate, send WhatsApp messages, give weather updates, play music, search the web, and fetch live cricket scores.")
    elif any(x in cmd for x in ["open hidden files", "show secret files", "open secret files"]):
        logger.debug("Hidden files access rejected")
        return "Sorry, I have no authority to access your secret information :("

    try:
        if os.getenv('GOOGLE_API_KEY'):
            from djangoapp.agent import ask_agent
            return ask_agent(cmd1, thread_id)
        result = dynamic_search(cmd)
        logger.debug(f"Dynamic search response: {result}")
        return result
    except Exception as e:
        logger.error(f"Error in dynamic search: {e}")
        return f"Error processing command: {str(e)}"