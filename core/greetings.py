from fuzzywuzzy import fuzz

GREETINGS = [
    "hi",
    "Good morning!",
    "Good afternoon!",
    "Good evening!",
    "Good night",
    "Good nyt",
    "hello",
    "Hi there!",
    "Hey!",
    "Greetings!",
    "Howdy!",
    "Salutations!",
    "Welcome!",
    "Nice to see you!",
    "It's a pleasure to meet you!",
    "How are you doing?",
    "How's it going?",
    "How's your day been?",
    "What's up?",
    "How have you been?",
    "Long time no see!",
    "What's new?",
    "How's everything in your world?"
]

# GREETINGS = ['dear sir/madam','pleased to meet you','its a pleasure to meet you','how do you do','good morning','good day','good evening',"""what's up""",'Hiya','Yo','kind regards','Farwell','All the best','goodbye','see you later','take care','bye','see ya','see you around','see you around','see you around','catch you later',"Hello!",

#     "Hi there!",

#     "hi",

#     "Good morning!",

#     "Good afternoon!",

#     "Good evening!",

#     "Hey, how's it going?",

#     "Howdy!",

#     "What's up?",

#     "Greetings!",

#     "Salutations!",

#     "How are you doing?",

#     "How's everything?",

#     "Nice to see you!",

#     "Long time no see!",

#     "Hey, what's happening?",

#     "How have you been?",

#     "How's your day going?",

#     "It's a pleasure to meet you!",

#     "Good to see you again!",

#     "Hey, what's going on?",

#     "Hey, nice to meet you!",

#     "Hope you're having a great day!",

#     "Wishing you a wonderful morning!",

#     "Good to have you here!",

#     "Greetings and salutations!",

#     "Hey, how have things been?",

#     "What's new with you?",

#     "Hey, hope you're doing well!",

#     "Sending warm greetings your way!",

#     "How's life treating you?",

#     "Hello, how's your week going?",

#     "Hey, it's great to see you!",

#     "Good day to you!",

#     "Hope you're enjoying your day!",

#     "Hi, how's the weather today?",

#     "Nice to catch up with you!",

#     "Hello, how's everything in your world?",

#     "Hey, hope your day is full of smiles!",

#     "Wishing you a fantastic day!",

#     "Hello, it's a pleasure to know you!",

#     "Hey, what's the latest news?",

#     "Hey, how's your weekend going?",

#     "Good to see you around!",

#     "Hey, hope you're having a fantastic time!",

#     "Hello, how are things with you?",

#     "Hey, sending good vibes your way!",

#     "Hope you're enjoying your evening!",

#     "Hi, how's your day treating you?",

#     "Nice to have you here!","Hello", "Greetings", "Welcome", "How are you?", "How are things?","evening of light", "Good day", "How's it going?", "What's up?", "Welcome", "Good night", "Morning of Light"]

def is_greeting(question):

    for temp in GREETINGS:

        if fuzz.ratio(question,temp)>70:

            return 1

    return 0

