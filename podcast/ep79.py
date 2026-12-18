# FuryVocab Weekend Special: Fury's Hotel Roleplay, check in, ask for things, fix problems and check out in English (play the guest out loud)
from pk import part
SCENES = {
 "s79_intro": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🏨", 450, 70, 140), ("🛎️", 690, 80, 120), ("🎭", 640, 250, 80)], "wave", "FURY'S HOTEL"),
 "s79_checkin": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🛎️", 460, 80, 130), ("🔑", 690, 100, 110), ("🪪", 640, 250, 80)], "point", "CHECK IN"),
 "s79_ask": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🧴", 460, 80, 130), ("📶", 690, 100, 110), ("🍳", 640, 250, 80)], "think", "ASK FOR THINGS"),
 "s79_problem": (("#FFE9F4", "#FFF7FB", "#E8D3BE"), [("🚿", 460, 80, 130), ("❄️", 690, 100, 110), ("🔊", 640, 250, 80)], "oops", "A PROBLEM IN THE ROOM"),
 "s79_service": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("📞", 460, 80, 130), ("🍽️", 690, 100, 110), ("🧺", 640, 250, 80)], "speak", "ROOM SERVICE"),
 "s79_checkout": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🧾", 460, 80, 130), ("🧳", 690, 100, 110), ("🚕", 640, 250, 80)], "yay", "CHECK OUT"),
}
PARTS = [
 part("intro", "Welcome to Fury's Hotel 🏨", "s79_intro", """
F Welcome to a weekend special on FuryVocab. Today, welcome to Fury's Hotel.
L I'm the guest. A guest is a person who stays at a hotel.
F And I'm the receptionist, the cleaner and the manager. Busy fox.
L You play the guest too. At each stop, learn the phrases, hear an example, then it's your turn.
F When you see your turn, say it out loud before Leo does.
L Five stops. Check in, ask for things, a problem in the room, room service and check out.
F Suitcase ready? Come in.
"""),
 part("checkin", "Stop 1 · Check In 🛎️", "s79_checkin", """
F Good evening, welcome to Fury's Hotel. How can I help you?
L Hi, I have a reservation under the name Leo.
F A reservation means you booked the room before.
L Under the name means the booking uses that name.
F Can I see your passport or ID, please?
L Here you go.
F You're in room four oh two, on the fourth floor. Here's your key card.
L What time is breakfast?
F Breakfast is from seven to ten in the restaurant.
L And what's the wifi password?
F It's on the card in your room.
L Your turn. You arrive at the hotel. Say you have a reservation. Hi, I have a reservation. |p
F Perfect. Room four oh two is yours.
"""),
 part("ask", "Stop 2 · Ask for Things 🧴", "s79_ask", """
F At a hotel, you can ask for many small things.
L Could I have an extra towel, please?
F Extra means one more.
L Could I get a late check out?
F Late check out means you leave the room later than normal.
L Is there a gym or a pool?
F Yes, the pool is on the top floor.
L Could you call a taxi for me tomorrow at eight?
F Of course.
L Can I leave my bags here after check out?
F Sure, we can store them at the front desk.
L Your turn. Ask for something for your room. Could I have. |p
F No problem. It's on the way.
"""),
 part("problem", "Stop 3 · A Problem in the Room 🚿", "s79_problem", """
F Ring ring. Front desk, Fury speaking.
L Hi, this is room four oh two. There's a problem with the shower.
F I'm sorry to hear that. What's wrong?
L There's no hot water.
F Good. Say exactly what's wrong.
L Also, the air conditioning isn't working.
F Isn't working means it's broken right now.
L And the room next door is very noisy.
F I'll send someone up right away.
L Send someone up means a worker comes to your room.
F Or would you like to change rooms?
L Yes, could I move to a quieter room?
F Your turn. Call the front desk about a problem. Hi, this is room. There's. |p
L Calm and clear. They will fix it.
"""),
 part("service", "Stop 4 · Room Service 📞", "s79_service", """
F Room service, how can I help?
L Room service means food brought to your room.
F I'd like to order dinner to my room, please.
L What would you like?
F A pasta and a fruit salad, please.
L How long will it take?
F About thirty minutes.
L Can I put it on my room bill?
F Put it on the room means pay for it later when you check out.
L Do you have laundry service?
F Yes, put your clothes in the bag before nine a m.
L Your turn. Order food to your room. I'd like to order. |p
F Delicious choice. Thirty minutes.
"""),
 part("checkout", "Stop 5 · Check Out 🧳", "s79_checkout", """
F Good morning. Are you checking out?
L Yes, I'd like to check out, please. Room four oh two.
F Did you take anything from the minibar?
L A minibar is a small fridge in the room with drinks and snacks.
F Just one water.
L Here is your bill. Bill means the list of what you pay.
F Sorry, what is this charge here?
L A charge is money on the bill for something.
F Oh, that's the room service from last night.
L Ah yes, the pasta. Thank you. Can I pay by card?
F Of course. How was your stay?
L It was great, thanks. The staff were very helpful.
F Your turn. Check out and ask about one charge. I'd like to check out. |p
L Smooth. You're a hotel pro.
"""),
 part("end", "Your Hotel Score 🏆", "s79_intro", """
F That's the end of your stay at Fury's Hotel. Did you say all five turns out loud?
L Five out of five means you can stay in any hotel in English.
F Let's review fast. What is a reservation? |p
L A room you booked before.
F What does late check out mean? |p
L You leave the room later than normal.
F What is a charge? |p
L Money on the bill for something.
F Your challenge is to say your next hotel check in out loud before you travel.
L More travel English and the City Survival game are at english dot fast furious markets dot com.
F Thanks for staying with us. Please come again.
L Can I keep the key card? It's very pretty.
F No. See you next time!
"""),
]
VOCAB = [
 ("reservation", "s79_checkin", "/ˌrezərˈveɪʃn/", "a booking made before"),
 ("key card", "s79_checkin", "/kiː kɑːrd/", "a card that opens the door"),
 ("extra", "s79_ask", "/ˈekstrə/", "one more"),
 ("late check out", "s79_ask", "/leɪt ˈtʃekaʊt/", "leave later than normal"),
 ("front desk", "s79_problem", "/frʌnt desk/", "the hotel reception"),
 ("room service", "s79_service", "/ruːm ˈsɜːrvɪs/", "food brought to your room"),
 ("minibar", "s79_checkout", "/ˈmɪnibɑːr/", "a small fridge in the room"),
 ("charge", "s79_checkout", "/tʃɑːrdʒ/", "money on the bill"),
]
