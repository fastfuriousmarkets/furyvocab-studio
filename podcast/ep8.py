# FuryVocab Weekend Special: City Survival, speak English through 6 real stops in a US city
F, L = "Fury", "Leo"
CITY = ("#E2F3FF", "#F5FBFF", "#CFD8E3")
SCENES = {
 "c_map": (CITY, [("🗺️", 450, 70, 140), ("🏙️", 690, 60, 130), ("🎒", 640, 250, 80)], "point", "CITY SURVIVAL"),
 "c_air": (CITY, [("🛂", 460, 80, 130), ("🧳", 690, 110, 110)], "listen", "STOP 1"),
 "c_taxi": (CITY, [("🚕", 460, 90, 140), ("📍", 700, 90, 100)], "point", "STOP 2"),
 "c_hotel": ("ROOM", [("🛎️", 460, 90, 120), ("🔑", 690, 100, 100), ("🏨", 620, 230, 90)], "wave", "STOP 3"),
 "c_food": ("CAFE", [("🍔", 460, 90, 130), ("🥤", 690, 110, 100), ("🧾", 640, 250, 80)], "speak", "STOP 4"),
 "c_lost": (CITY, [("🧭", 460, 80, 130), ("🚇", 690, 100, 120)], "think", "STOP 5"),
 "c_help": (CITY, [("💊", 460, 90, 120), ("🏥", 690, 90, 120)], "warn", "STOP 6"),
 "c_win": (CITY, [("🏆", 470, 60, 140), ("🎉", 690, 90, 110), ("⭐", 640, 250, 80)], "yay", "YOU SURVIVED"),
}
def stop(key, title, intro, lines, tip):
    out = [(F, intro)]
    for who, prompt, answer in lines:
        out.append((F, who))
        out.append((L, "Your line: " + prompt, "pause"))
        out.append((L, answer))
    out.append((F, tip))
    return (key, title, key, out)

PARTS = [
 ("intro", "Welcome to City Survival 🏙️", "c_map", [
  (F, "Hi everyone, welcome to a weekend special on FuryVocab. I'm Fury."),
  (L, "And I'm Leo. Today is not a normal podcast. Today is a game."),
  (F, "It's called City Survival. You just landed in a big city in the United States, and you need English to get through six stops."),
  (L, "The airport, a taxi, the hotel, a restaurant, getting lost, and a pharmacy."),
  (F, "Here's how it works. I'll play the local people. Leo is the traveler. But before Leo speaks, it's your turn."),
  (L, "You'll see your line on the screen. Say it out loud in the pause. Then listen to my version and compare."),
  (F, "Don't worry about being perfect. If you say something that works, you survive the stop."),
  (L, "Ready? Grab your passport. Let's land."),
 ]),
 stop("c_air", "Stop 1 · The Airport 🛂", "Stop one. Passport control. The officer looks at you.", [
  ("Hi. What's the purpose of your visit?", "Say you're here on vacation for one week.", "I'm here on vacation. I'm staying for one week."),
  ("Where are you staying?", "Say you're staying at a hotel downtown.", "I'm staying at a hotel downtown."),
  ("Okay, enjoy your stay. Next!", "Say thank you and ask where baggage claim is.", "Thank you! Could you tell me where baggage claim is?"),
  ("It's down the escalator, on your left.", "Ask about your missing suitcase at the desk.", "Hi, my suitcase didn't come out. Could you help me?"),
 ], "Stop one survived! Key words: purpose of your visit, baggage claim, and could you help me."),
 stop("c_taxi", "Stop 2 · The Taxi 🚕", "Stop two. You get in a taxi outside the airport.", [
  ("Hi there, where to?", "Give the hotel name and address.", "Hi! Could you take me to the Grand Hotel on Fifth Street, please?"),
  ("Sure. Traffic's pretty bad right now.", "Ask how long it will take.", "No problem. About how long will it take?"),
  ("Around forty minutes.", "Ask if you can pay by card.", "Okay. Can I pay by card?"),
  ("Here we are. That's forty two fifty.", "Tell the driver to keep the change.", "Here's fifty. Keep the change. Thanks!"),
 ], "Stop two survived! Key words: where to, about how long, and keep the change, which means the driver can keep the extra money."),
 stop("c_hotel", "Stop 3 · The Hotel 🛎️", "Stop three. The hotel front desk.", [
  ("Good evening! Checking in?", "Say yes and that you have a reservation.", "Yes, hi. I have a reservation under the name Leo Tran."),
  ("Great, I see it. Here's your key card. Room four twelve.", "Ask what time breakfast is.", "Thanks! What time is breakfast?"),
  ("From six thirty to ten, on the first floor.", "Ask for the wifi password.", "Perfect. And what's the wifi password?"),
  ("It's on the card in your room.", "Ask for a late checkout tomorrow.", "One more thing. Is it possible to get a late checkout?"),
 ], "Stop three survived! Key words: reservation under the name, key card, and late checkout."),
 stop("c_food", "Stop 4 · The Restaurant 🍔", "Stop four. You're hungry. You walk into a busy diner.", [
  ("Hi! How many?", "Say it's just you, a table for one.", "Just one, please."),
  ("Can I get you something to drink?", "Ask for water and a minute to decide.", "Just water for now, thanks. Could I have a minute?"),
  ("Ready to order?", "Order a burger with fries, no onions.", "Yes, I'll have the burger with fries, but no onions, please."),
  ("How was everything?", "Say it was great and ask for the check.", "It was great, thanks! Could I get the check, please?"),
 ], "Stop four survived! Key words: just one, for now, no onions, and the check, which means the bill in American English."),
 stop("c_lost", "Stop 5 · Getting Lost 🧭", "Stop five. Your phone is dead, and you're lost. You stop someone on the street.", [
  ("Hey, you look lost. Need help?", "Say yes and ask for the nearest subway station.", "Yes, thank you! Do you know where the nearest subway station is?"),
  ("Go straight two blocks, then turn right.", "Repeat the directions to check.", "So, straight two blocks, then right?"),
  ("Exactly. You can't miss it.", "Ask if it's far to walk.", "Great. Is it far to walk?"),
  ("Nah, about five minutes.", "Thank the person warmly.", "Thanks so much. You saved my day!"),
 ], "Stop five survived! Key words: nearest, go straight, turn right, and you can't miss it, which means it's very easy to find."),
 stop("c_help", "Stop 6 · The Pharmacy 💊", "Last stop. You have a headache and a sore throat. You go to a pharmacy.", [
  ("Hi, can I help you?", "Describe your symptoms.", "Hi. I have a headache and a sore throat."),
  ("How long have you had it?", "Say since yesterday.", "Since yesterday."),
  ("Okay, this one helps with both. Take it twice a day after meals.", "Check the instructions.", "Twice a day after meals. Got it."),
  ("Any allergies to medicine?", "Say you don't think so, and ask when to see a doctor.", "Not that I know of. When should I see a doctor?"),
 ], "Stop six survived! Key words: sore throat, since yesterday, got it, and not that I know of. And remember, for anything serious, always ask a real doctor."),
 ("win", "You Survived the City! 🏆", "c_win", [
  (L, "We did it! Six stops, all survived."),
  (F, "And you did too, if you spoke in every pause. Give yourself a high five."),
  (L, "Let's count your score. One point for every pause where you said something that worked."),
  (F, "Twenty points or more? You're ready to travel. Fifteen to nineteen? Very good, play again next week. Under fifteen? Perfect reason to replay this video."),
  (L, "Tell us your score in the comments. And which stop was the hardest for you?"),
  (F, "Here's a bonus challenge: play it again, but this time, cover the screen and say your line without reading."),
  (L, "That's how you go from reading English to speaking English."),
  (F, "If you want more games like this, visit our website, english dot fast furious markets dot com."),
  (L, "There are real life speaking games, shadowing practice and smart review, so these phrases stay in your head."),
  (F, "Thanks for playing City Survival with FuryVocab. Subscribe for a new lesson every day."),
  (L, "See you on the next adventure!"),
  (F, "Bye!"),
 ]),
]
VOCAB = [
 ("purpose of your visit", "c_air", "/ˈpɝːpəs əv jʊr ˈvɪzɪt/", "why you came to the country"),
 ("baggage claim", "c_air", "/ˈbæɡɪdʒ kleɪm/", "where you collect your bags"),
 ("where to", "c_taxi", "/wer tuː/", "where do you want to go?"),
 ("keep the change", "c_taxi", "/kiːp ðə tʃeɪndʒ/", "you can keep the extra money"),
 ("reservation", "c_hotel", "/ˌrezɚˈveɪʃən/", "a booking made before"),
 ("late checkout", "c_hotel", "/leɪt ˈtʃekaʊt/", "leaving the room later than usual"),
 ("for now", "c_food", "/fɚ naʊ/", "at this moment"),
 ("the check", "c_food", "/ðə tʃek/", "the bill in a restaurant"),
 ("nearest", "c_lost", "/ˈnɪrɪst/", "the closest"),
 ("you can't miss it", "c_lost", "/juː kænt mɪs ɪt/", "very easy to find"),
 ("sore throat", "c_help", "/sɔːr θroʊt/", "pain in your throat"),
 ("not that i know of", "c_help", "/nɑːt ðæt aɪ noʊ əv/", "I don't think so"),
]
