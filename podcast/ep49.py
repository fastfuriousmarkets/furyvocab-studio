# FuryVocab Podcast Episode 49: Talk About Your Phone and Apps in English
from pk import part
SCENES = {
 "p49_hello": (("#E9F4FF", "#F7FBFF", "#CFD8E3"), [("📱", 460, 80, 130), ("📶", 690, 90, 110), ("🔔", 640, 240, 90)], "wave", "PHONE TALK"),
 "p49_parts": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("📱", 460, 80, 130), ("🔋", 690, 100, 110), ("🔌", 640, 240, 90)], "point", "YOUR PHONE"),
 "p49_apps": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🗺️", 460, 80, 130), ("🎵", 690, 100, 110), ("📷", 640, 240, 90)], "speak", "APPS"),
 "p49_trouble": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🪫", 460, 80, 130), ("❌", 690, 100, 110), ("😫", 640, 240, 90)], "oops", "TROUBLE"),
 "p49_habits": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🌙", 460, 80, 130), ("📵", 690, 100, 110), ("📚", 640, 240, 90)], "think", "HABITS"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p49_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. My screen time report arrived. I didn't open it.
F Brave.
L Self care.
F Today we talk about your phone and apps in English.
L Parts and actions, apps you use, problems, and habits.
F These words come up every single day.
L When you hear your turn, pause and speak.
F Unlock your brain. Let's start.
"""),
 part("parts", "Part 1 · Using Your Phone 📱", "p49_parts", """
F First you unlock your phone.
L Unlock means open it with a code, your finger or your face.
F Then you swipe.
L Swipe means slide your finger across the screen.
F You can scroll up and down.
L Scroll means move through a page.
F Tap an icon to open an app.
L An icon is the small picture for an app.
F Turn the volume up or down.
L Put it on silent in a meeting or a cinema.
F Charge the battery with a charger.
L Can I borrow your charger?
F The most popular question in any office.
L Your turn. Ask to borrow a charger. Can I. |p
F Polite and urgent. Perfect.
"""),
 part("apps", "Part 2 · Your Favorite Apps 🗺️", "p49_apps", """
F What apps do you use the most?
L I use a map app to find places.
F I listen to music and podcasts.
L Hello, listeners.
F I download an app, and later I delete it.
L Download means get it from the internet onto your phone.
F I sign up with my email.
L Sign up means create a new account.
F Then I log in.
L Log in means enter your account.
F Turn on notifications, or turn them off.
L A notification is a message that pops up.
F This app is really handy.
L Handy means useful and easy.
F Your turn. Name your favorite app and why. My favorite app is. |p
L Good choice. I'm downloading it now.
"""),
 part("trouble", "Part 3 · When Things Go Wrong 🪫", "p49_trouble", """
F Phones love to break at the worst moment.
L My battery is dead.
F Dead means it has no power.
L I'm running out of storage.
F Storage is the space for your photos and apps. Run out means have none left.
L The app keeps crashing.
F Crashing means it closes by itself.
L My screen is cracked.
F Cracked means it has a line or a break in the glass.
L I've got no signal.
F Signal is the connection to the phone network.
L Have you tried turning it off and on again?
F It really does work sometimes.
L I forgot my password.
F Tap reset password, and check your email.
L Your turn. Say your battery is dead. My. |p
F Quick, find a charger.
"""),
 part("habits", "Part 4 · Phone Habits 📵", "p49_habits", """
F Let's talk about habits.
L I check my phone as soon as I wake up.
F As soon as means right after.
L I spend hours scrolling.
F I'm trying to cut my screen time.
L Screen time is how long you look at a screen.
F I leave my phone in another room at night.
L I keep in touch with my family on video calls.
F Keep in touch means stay in contact.
L Do you mind if I take this call?
F That's the polite way to answer during a chat.
L Sorry, I was miles away. I was looking at my phone.
F Miles away means not paying attention.
L Your turn. Describe one phone habit. I usually. |p
F Honest answer. Thank you.
"""),
 part("fix", "Quick Fixes 🔧", "p49_parts", """
F Let's fix some phone mistakes.
L Number one. Open the light.
F Say, turn on the light, or turn on your phone.
L Number two. I will call to you.
F Say, I'll call you. No to.
L Number three. I have a new handphone.
F In most places, say phone or cell phone.
L Your turn. Say you'll call your friend tonight. I'll. |p
F Call you tonight. Natural.
"""),
 part("recap", "Review and Quiz 📝", "p49_hello", """
F Quiz time. Answer before Leo does.
F What means slide your finger on the screen? |p
L Swipe.
F What means create a new account? |p
L Sign up.
F What means an app closes by itself? |p
L It crashes.
F What means stay in contact? |p
L Keep in touch.
F What's the space for photos and apps? |p
L Storage.
F Nicely done. Your challenge is to set your phone to English for one hour.
L And practice speaking at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! Still not opening that report.
"""),
]
VOCAB = [
 ("swipe", "p49_parts", "/swaɪp/", "slide your finger"),
 ("scroll", "p49_parts", "/skroʊl/", "move through a page"),
 ("sign up", "p49_apps", "/saɪn ʌp/", "create an account"),
 ("notification", "p49_apps", "/ˌnoʊtɪfɪˈkeɪʃən/", "a pop up message"),
 ("handy", "p49_apps", "/ˈhændi/", "useful"),
 ("storage", "p49_trouble", "/ˈstɔːrɪdʒ/", "space for files"),
 ("crash", "p49_trouble", "/kræʃ/", "close by itself"),
 ("signal", "p49_trouble", "/ˈsɪɡnəl/", "network connection"),
 ("keep in touch", "p49_habits", "/kiːp ɪn tʌtʃ/", "stay in contact"),
]
