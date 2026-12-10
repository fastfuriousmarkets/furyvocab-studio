# FuryVocab Weekend Special: City Survival 2, a speaking game with six new stops (post office, bike rental, ticket desk, laundromat, lost and found, food truck)
from pk import part
SCENES = {
 "s43_intro": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🗺️", 450, 70, 140), ("🏙️", 690, 80, 120), ("🎮", 640, 250, 80)], "wave", "CITY SURVIVAL 2"),
 "s43_post": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("📦", 460, 80, 130), ("📮", 690, 100, 110), ("⚖️", 640, 250, 80)], "speak", "POST OFFICE"),
 "s43_bike": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🚲", 460, 80, 130), ("⛑️", 690, 100, 110), ("🔒", 640, 250, 80)], "point", "BIKE RENTAL"),
 "s43_ticket": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🎟️", 460, 80, 130), ("🎭", 690, 100, 110), ("🪑", 640, 250, 80)], "yay", "TICKET DESK"),
 "s43_wash": (("#E6FFF4", "#F6FFFB", "#CFE7DC"), [("🧺", 460, 80, 130), ("🫧", 690, 100, 110), ("🪙", 640, 250, 80)], "think", "LAUNDROMAT"),
 "s43_lost": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🎒", 460, 80, 130), ("🔎", 690, 100, 110), ("😟", 640, 250, 80)], "oops", "LOST AND FOUND"),
 "s43_food": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("🚚", 460, 80, 130), ("🌮", 690, 100, 110), ("😋", 640, 250, 80)], "yay", "FOOD TRUCK"),
}
PARTS = [
 part("intro", "Welcome to City Survival 2 🗺️", "s43_intro", """
F Welcome to a weekend special on FuryVocab. It's City Survival, round two.
L I survived round one, mostly by pointing.
F No pointing today. We have six stops in a new city, and you do the talking.
L At each stop you learn the phrases, hear an example, and then you play.
F When you see your turn, say your answer out loud before Leo does.
L Give yourself one point for each stop. Six points is a champion.
F A post office, a bike rental, a ticket desk, a laundromat, lost and found, and a food truck.
L Save the food for last. Smart design.
F Shoes on. Here we go.
"""),
 part("post", "Stop 1 · The Post Office 📦", "s43_post", """
F Stop one. You want to send a gift to a friend in another country.
L Start with, I'd like to send this package, please.
F A package is a box or parcel. In British English, people often say parcel.
L The clerk asks, what's inside?
F Say, it's a book and a scarf. Nothing fragile.
L Fragile means easy to break.
F How long will it take to arrive?
L And, how much is it to send it by air?
F You may hear, do you want tracking?
L Tracking lets you follow where the package is.
F Then, please fill in this customs form.
L Customs is the check for goods going into a country.
F Listen to the example.
L Hi, I'd like to send this package to Canada. How long will it take?
F About ten days. Would you like tracking?
L Yes, please. How much is that?
F Your turn. Send a parcel and ask how long it takes. |p
L I'd like to send this package. How long will it take to arrive? One point.
"""),
 part("bike", "Stop 2 · The Bike Rental 🚲", "s43_bike", """
F Stop two. You want to explore the city on two wheels.
L I'd like to rent a bike for the afternoon.
F Rent means pay to use something for a short time.
L How much is it per hour?
F Per means for each. Is there a daily rate?
L A rate is a fixed price.
F Ask about safety. Does it come with a helmet and a lock?
L Come with means is included.
F They may ask for a deposit or an ID.
L And ask, where do I drop it off?
F Drop off means return it to a place.
L And what time does it have to be back?
F Listen. Hi, I'd like to rent a bike until five.
L Sure. It's four an hour, and the lock is free. Bring it back here.
F Your turn. Rent a bike and ask about a helmet. |p
L I'd like to rent a bike. Does it come with a helmet? One point.
"""),
 part("ticket", "Stop 3 · The Ticket Desk 🎟️", "s43_ticket", """
F Stop three. There's a show tonight.
L Do you have any tickets left for tonight?
F Left means still available.
L Two adults and one child, please.
F Where are the seats? Ask, could we sit near the front?
L Or, is there an aisle seat?
F An aisle seat is next to the walking space.
L Ask about the time. What time do the doors open?
F And the length. How long does the show last?
L Last means continue.
F Is there a student discount?
L A discount is money taken off the price.
F Listen. Two tickets for the eight o'clock show, please.
L We have two seats together in row F.
F Perfect. Is there a student discount?
F Your turn. Buy two tickets and ask about the seats. |p
L Two tickets, please. Could we sit near the front? One point.
"""),
 part("wash", "Stop 4 · The Laundromat 🧺", "s43_wash", """
F Stop four. Your clothes need help.
L A laundromat is a shop with washing machines. In Britain, a launderette.
F Is this machine free?
L Here free means nobody is using it, not zero price.
F How does it work?
L Do I pay with coins or by card?
F A load is the amount you wash at one time.
L How long does one load take?
F Where can I get detergent?
L Detergent is soap for clothes.
F And the dryer. Which one is the dryer?
L If a machine fails, say, excuse me, this one took my coins but didn't start.
F Listen. Excuse me, is this machine free?
L Yes, go ahead. Put the coins in first, then press start.
F Your turn. A machine took your money. Tell the staff. |p
L Excuse me, this machine took my coins but didn't start. One point.
"""),
 part("lost", "Stop 5 · Lost and Found 🎒", "s43_lost", """
F Stop five. Your backpack is missing.
L Breathe. Then go to lost and found.
F Say, I think I left my backpack on the number twelve tram.
L I left it is better than I forgot it when you name the place.
F They ask, can you describe it?
L It's a small green backpack with a fox keyring.
F Order the words well. Size, color, then thing.
L What was inside?
F A notebook, a water bottle and a blue umbrella.
L When did you last see it? Around two o'clock.
F And leave your contact. Here's my number. Could you call me if it turns up?
L Turn up means appear or be found.
F Listen. Hi, I think I left a small black bag here this morning.
L Does it have a red tag?
F Yes, that's mine. Thank you so much.
F Your turn. Describe your lost bag. It's a. |p
L It's a small green backpack with a fox keyring. One point.
"""),
 part("food", "Stop 6 · The Food Truck 🌮", "s43_food", """
F Last stop. You've earned some food.
L A food truck is a small kitchen on wheels.
F Ask, what's good here? Or, what do you recommend?
L Recommend means say what you think is good.
F Could I get the tacos, please? No onions.
L Is it spicy?
F Could you make it mild?
L Mild means not very hot or strong.
F The seller may ask, anything to drink?
L Just water, thanks.
F And, what's the name for the order?
L Leo. Or Hungry.
F Listen. Hi, what do you recommend today?
L The bean tacos are popular. They're a bit spicy.
F I'll try them. Could you make them mild?
L Sure. Name for the order?
F Your turn. Order something and change one thing. |p
L Could I get the tacos, without onions, please? One point.
"""),
 part("final", "Final Round · No Help 🏆", "s43_intro", """
F Final round. No examples. Answer quickly.
F You want to send a parcel. |p
F You want to rent a bike for two hours. |p
F You need two seats for tonight. |p
F A washing machine will not start. |p
F Your keys were left on a train. |p
F You want your food less spicy. |p
L I'm sweating, and I wrote the questions.
F Count your points. Four is great. Six means you're ready for the city.
L Anything lower means play again. The city is patient.
"""),
 part("recap", "Wrap Up and Quiz 📝", "s43_intro", """
F Quick check. What means easy to break? |p
L Fragile.
F What means return something to a place? |p
L Drop it off.
F What do you call money taken off a price? |p
L A discount.
F What means appear or be found? |p
L Turn up.
F What's the word for not very spicy? |p
L Mild.
F Great game. Play again tomorrow and be faster.
L More speaking practice is at english dot fast furious markets dot com.
F Thanks for playing. Bye!
L Bye! I'm going to find my backpack.
"""),
]
VOCAB = [
 ("fragile", "s43_post", "/ˈfrædʒəl/", "easy to break"),
 ("tracking", "s43_post", "/ˈtrækɪŋ/", "follow the package"),
 ("rent", "s43_bike", "/rent/", "pay to use for a while"),
 ("drop it off", "s43_bike", "/drɑːp ɪt ɔːf/", "return it"),
 ("aisle seat", "s43_ticket", "/aɪl siːt/", "seat by the walkway"),
 ("discount", "s43_ticket", "/ˈdɪskaʊnt/", "money off"),
 ("load", "s43_wash", "/loʊd/", "one wash"),
 ("detergent", "s43_wash", "/dɪˈtɜːrdʒənt/", "soap for clothes"),
 ("turns up", "s43_lost", "/tɜːrnz ʌp/", "is found"),
 ("recommend", "s43_food", "/ˌrekəˈmend/", "say what is good"),
 ("mild", "s43_food", "/maɪld/", "not very spicy"),
]
