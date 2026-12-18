# FuryVocab Podcast Episode 61: Talk About Travel Plans and Dream Holidays in English (will, going to, booking, packing and wishes)
from pk import part
SCENES = {
 "p61_hello": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🌍", 460, 80, 130), ("✈️", 690, 90, 110), ("🏝️", 640, 240, 90)], "wave", "DREAM HOLIDAYS"),
 "p61_plan": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🗺️", 460, 80, 130), ("📅", 690, 100, 110), ("🤔", 640, 240, 90)], "think", "MAKING PLANS"),
 "p61_book": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("💻", 460, 80, 130), ("🏨", 690, 100, 110), ("💳", 640, 240, 90)], "point", "BOOKING"),
 "p61_pack": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🧳", 460, 80, 130), ("🩴", 690, 100, 110), ("🕶️", 640, 240, 90)], "yay", "PACKING"),
 "p61_dream": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("🏔️", 460, 80, 130), ("🌅", 690, 100, 110), ("⭐", 640, 240, 90)], "speak", "DREAM TRIPS"),
 "p61_talk": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🚉", 460, 80, 130), ("☕", 690, 100, 110), ("💬", 640, 240, 90)], "wave", "CHATTING ABOUT TRIPS"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p61_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I already packed my bag. The trip is in six months.
F Today we talk about travel plans and dream holidays.
L Where to go, how to book, what to pack and where to dream.
F We use two future forms today.
L Going to for plans, and will for quick decisions and hopes.
F People love to share travel talk, so it is great for making friends.
L When you hear your turn, pause and speak.
F Let's start planning.
"""),
 part("plan", "Part 1 · Making Plans 🗺️", "p61_plan", """
F First, talk about what you plan to do.
L I'm going to visit my cousin in Canada this year.
F Going to is for a plan you already made.
L We're going to stay for two weeks.
F What are you going to do there?
L We're going to explore the city and try local food.
F Explore means walk around and discover a place.
L Local means from that area.
F For a quick decision, use will.
L I haven't decided yet. Maybe I'll take the train.
F Maybe I'll means I think I will, but I'm not sure.
L I'll check the prices tonight is a typical quick decision.
F Don't say, I will going to. Choose one form.
L Your turn. Say a trip you're going to take. I'm going to visit. |p
F Nice. Now say a maybe. Maybe I'll. |p
L Clear plans and soft maybes. Perfect.
"""),
 part("book", "Part 2 · Booking Online 💻", "p61_book", """
F Next, booking the trip.
L I need to book a flight and a hotel.
F Book means arrange and pay in advance.
L Do you want a return ticket or a one way ticket?
F A return ticket takes you there and back.
L A one way ticket only goes there.
F Is breakfast included?
L Included means it's part of the price.
F Is there free cancellation?
L Free cancellation means you can cancel without paying.
F Always check the fine print before you click.
L Fine print means the small, important rules at the bottom.
F To reserve a room, say, I'd like to book a double room for three nights.
L A double room has a bed for two people.
F Your turn. Ask to book a room for two nights. I'd like to book. |p
L Polite and clear. The hotel says yes.
"""),
 part("pack", "Part 3 · Packing the Bag 🧳", "p61_pack", """
F Now the fun part. Packing.
L I always pack too much.
F Pack light means take only what you need.
L I'll bring a jacket in case it rains.
F In case means just to be ready for something.
L Don't forget your charger and a travel adapter.
F An adapter lets your plug fit a different socket.
L I'm going to roll my clothes to save space.
F Roll means make into a tube shape.
L Sunscreen, sunglasses and a hat.
F A small first aid kit is smart, too.
L Put your important papers in your hand bag.
F Hand bag means the small bag you keep with you.
L Your turn. Name three things you're going to pack. I'm going to pack. |p
F Great. Your bag is ready.
"""),
 part("dream", "Part 4 · Dream Holidays 🏔️", "p61_dream", """
F Let's dream a little.
L If I could go anywhere, I'd go to Japan.
F I'd means I would. It's for a dream.
L I'd love to see the cherry blossoms.
F Cherry blossoms are the pink spring flowers on cherry trees.
L I'd also like to sleep in a mountain hut.
F One day I want to see the northern lights.
L The northern lights are colorful lights in the night sky.
F I'd rather relax on a quiet beach than visit a busy city.
L I'd rather means I prefer.
F What is your dream holiday?
L A slow trip by train through small villages.
F A bucket list is a list of things you want to do in life.
L Your turn. Say your dream holiday. I'd love to. |p
F Beautiful. Now we all want to go.
"""),
 part("talk", "Part 5 · Chatting About Trips ☕", "p61_talk", """
F People ask about travel all the time.
L Have you got any holiday plans?
F A natural reply is, not yet, but I'd love to go somewhere warm.
L Where are you heading this summer?
F Heading means going toward.
L Have you ever been to Italy?
F Yes, once. It was fantastic.
L Fantastic is a strong, positive word.
F Any tips for first time visitors?
L Book early and go in the quiet season.
F Quiet season means when there are fewer tourists.
L Send me a postcard.
F Postcard means a card with a picture of the place.
L Your turn. Ask someone about their holiday plans. Have you got. |p
F Friendly. Travel chat is easy now.
"""),
 part("fix", "Quick Fixes 🔧", "p61_hello", """
F Let's fix some travel plan mistakes.
L Number one. I will to travel next month.
F No to after will. Say, I will travel.
L Number two. I'm going to visit to Paris.
F Skip the second to. Say, I'm going to visit Paris.
L Number three. I go to Spain tomorrow.
F For a plan, say, I'm going to Spain tomorrow.
L Number four. I'm agree with the plan.
F Say, I agree with the plan.
L Your turn. Say one clean plan sentence. We're going to. |p
F Good. Your plans are well organized.
"""),
 part("practice", "Practice · At the Travel Desk 🎧", "p61_hello", """
F Now a chat. I'm the agent. Leo wants a holiday.
F Hello! How can I help you today?
L Hi. I'm looking for a week by the sea.
F Sure. When are you going to travel?
L In the spring. I'd like a quiet place, with breakfast included.
F I'll check the options. Do you want a return flight too?
L Yes, please. And free cancellation if possible.
F No problem. I'll send the details by email.
L Thank you very much. I'm so excited.
F Your turn. You're Leo. Say where you want to go. |p
L Ask if breakfast is included. |p
F Thank the agent. |p
L Perfect. The suitcase is smiling.
"""),
 part("recap", "Review and Quiz 📝", "p61_hello", """
F Quiz time. Answer before Leo does.
F Which form is for a plan you already made? |p
L Going to.
F What does a return ticket mean? |p
L There and back.
F What does in case mean? |p
L To be ready for something.
F What do we call a list of life dreams? |p
L A bucket list.
F What does included mean? |p
L Part of the price.
F Excellent. Your challenge is to tell a friend your dream trip today.
L More travel English is at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to practice packing the printer.
"""),
]
VOCAB = [
 ("explore", "p61_plan", "/ɪkˈsplɔːr/", "discover a place"),
 ("return ticket", "p61_book", "/rɪˈtɜːrn ˈtɪkɪt/", "there and back"),
 ("included", "p61_book", "/ɪnˈkluːdɪd/", "part of the price"),
 ("fine print", "p61_book", "/faɪn prɪnt/", "small important rules"),
 ("in case", "p61_pack", "/ɪn keɪs/", "to be ready"),
 ("adapter", "p61_pack", "/əˈdæptər/", "fits a plug"),
 ("I'd rather", "p61_dream", "/aɪd ˈræðər/", "I prefer"),
 ("bucket list", "p61_dream", "/ˈbʌkɪt lɪst/", "life dreams"),
]
