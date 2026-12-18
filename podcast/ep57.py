# FuryVocab Weekend Special: City Survival 3, a speaking game with six new stops (bank, hair salon, gym, car rental, tourist information, phone repair)
from pk import part
SCENES = {
 "s57_intro": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🗺️", 450, 70, 140), ("🏙️", 690, 80, 120), ("🎮", 640, 250, 80)], "wave", "CITY SURVIVAL 3"),
 "s57_bank": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🏦", 460, 80, 130), ("💳", 690, 100, 110), ("🪙", 640, 250, 80)], "speak", "THE BANK"),
 "s57_hair": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("💇", 460, 80, 130), ("✂️", 690, 100, 110), ("🪞", 640, 250, 80)], "yay", "HAIR SALON"),
 "s57_gym": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🏋️", 460, 80, 130), ("📝", 690, 100, 110), ("🧴", 640, 250, 80)], "point", "THE GYM"),
 "s57_car": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("🚗", 460, 80, 130), ("🔑", 690, 100, 110), ("⛽", 640, 250, 80)], "think", "CAR RENTAL"),
 "s57_info": (("#E6FFF4", "#F6FFFB", "#CFE7DC"), [("ℹ️", 460, 80, 130), ("🗺️", 690, 100, 110), ("🎫", 640, 250, 80)], "wave", "TOURIST INFO"),
 "s57_phone": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("📱", 460, 80, 130), ("🔧", 690, 100, 110), ("💥", 640, 250, 80)], "oops", "PHONE REPAIR"),
}
PARTS = [
 part("intro", "Welcome to City Survival 3 🗺️", "s57_intro", """
F Welcome to a weekend special on FuryVocab. It's City Survival, round three.
L I survived rounds one and two. I'm basically a hero.
F Today there are six more stops, and you do the talking.
L At each stop you learn the phrases, hear an example, and then you play.
F When you see your turn, say your answer out loud before Leo does.
L Give yourself one point for each stop. Six points is a champion.
F A bank, a hair salon, a gym, a car rental, tourist information and a phone repair shop.
L Please fix my phone before the final round.
F Shoes on. Here we go.
"""),
 part("bank", "Stop 1 · The Bank 🏦", "s57_bank", """
F Stop one. You need a bank account in a new city.
L I'd like to open a bank account, please.
F An account is a place where the bank keeps your money.
L They ask, can I see some ID?
F ID means identification, like a passport.
L Do you have proof of address?
F Proof of address is a paper that shows where you live.
L Ask, are there any monthly fees?
F A fee is money you pay for a service.
L Ask, how long does it take to get my card?
F Then, can I use online banking?
L Online banking means managing money on a website or app.
F Listen. Hi, I'd like to open a bank account.
L Sure. May I see your passport and proof of address?
F Here you are. Are there any monthly fees?
F Your turn. Open an account and ask about fees. |p
L I'd like to open a bank account. Are there any monthly fees? One point.
"""),
 part("hair", "Stop 2 · The Hair Salon 💇", "s57_hair", """
F Stop two. You want a new look.
L Hi, I'd like to book a haircut.
F Book means reserve a time.
L Do you have any openings this afternoon?
F An opening is a free time slot.
L Say what you want. Just a trim, please.
F A trim is a very small cut.
L Or, could you take about two inches off?
F Take off means cut away.
L Ask for a style. Could I have bangs?
F Bangs is American. British people say a fringe.
L And say, not too short, please.
F Listen. What would you like today?
L A trim, and could you keep the layers?
F Of course. Would you like it washed first?
F Your turn. Ask for a trim and say not too short. |p
L Could I have a trim? Not too short, please. One point.
"""),
 part("gym", "Stop 3 · The Gym 🏋️", "s57_gym", """
F Stop three. You want to get fit.
L I'd like to sign up for a membership.
F A membership gives you the right to use the place.
L What are the opening hours?
F Is there a joining fee?
L Do you have a monthly plan or a yearly plan?
F A plan is a payment choice.
L Can I try it for a day first?
F A day pass lets you visit once.
L Where are the lockers and the showers?
F A locker is a small cabinet with a lock.
L Do you offer classes, like yoga or spinning?
F Listen. Hi, I'd like to sign up for a monthly membership.
L Sure. Fill in this form. Would you like a tour?
F Yes, please. Do you offer yoga classes?
F Your turn. Ask for a day pass and the opening hours. |p
L Could I get a day pass? What are the opening hours? One point.
"""),
 part("car", "Stop 4 · The Car Rental 🚗", "s57_car", """
F Stop four. You want to drive out of the city.
L I'd like to rent a car for three days.
F Pick up means collect the car.
L Where do I pick it up and drop it off?
F Is insurance included?
L Insurance pays for damage or loss.
F Is it automatic or manual?
L Automatic means no clutch. Manual means you change gears.
F Does it have a full tank?
L A full tank is full of fuel.
F Return it with a full tank.
L Is there a limit on the mileage?
F Mileage means the distance you drive.
L Listen. I'd like to rent a small car for three days.
F Automatic or manual? Is insurance included?
L Yes. Please bring it back with a full tank.
F Your turn. Rent a car and ask about insurance. |p
L I'd like to rent a car. Is insurance included? One point.
"""),
 part("info", "Stop 5 · Tourist Information ℹ️", "s57_info", """
F Stop five. You have a free afternoon.
L Hi, could you recommend something to do nearby?
F Nearby means close to here.
L Do you have a map of the city?
F Is it free? Is it within walking distance?
L Within walking distance means you can walk there.
F What are the opening hours of the museum?
L Is there a guided tour in English?
F A guided tour has a guide who explains things.
L Where can I buy tickets?
F Is there a discount for students?
L Listen. Hi, can you recommend a good place to see the sunset?
F The hill park is great. It's a twenty minute walk.
L Do you have a map? Thank you so much.
F Your turn. Ask for a map and a recommendation. |p
L Do you have a map? Could you recommend something nearby? One point.
"""),
 part("phone", "Stop 6 · Phone Repair 📱", "s57_phone", """
F Last stop. Your screen is cracked.
L Hi, my screen is cracked. Can you fix it?
F Cracked means with lines from a hit.
L How much will it cost?
F How long will it take?
L Can I wait, or do I need to leave it here?
F Leave means give it to them for a while.
L Is there a warranty on the repair?
F A warranty is a promise to fix it again if it fails.
L Will I lose my data?
F Data means photos, messages and files.
L Listen. Hi, my phone won't charge.
F Let me take a look. It's probably the charging port.
L How much will it be? Can I wait?
F Your turn. Say what's wrong and ask how long it takes. |p
L My screen is cracked. How long will it take? One point.
"""),
 part("final", "Final Round · No Help 🏆", "s57_intro", """
F Final round. No examples. Answer quickly.
F You want to open a bank account. |p
F You want a trim, not too short. |p
F You want a day pass for the gym. |p
F You want to rent an automatic car. |p
F You need a map and a recommendation. |p
F Your phone's screen is cracked. |p
L I need a rest after that.
F Count your points. Four is great. Six means you're ready for any city.
L Anything lower means play again. The city is patient.
"""),
 part("recap", "Wrap Up and Quiz 📝", "s57_intro", """
F Quick check. What's a paper that shows where you live? |p
L Proof of address.
F What's a very small haircut? |p
L A trim.
F What's a pass that lets you visit once? |p
L A day pass.
F What means the distance you drive? |p
L Mileage.
F What's a promise to fix it again? |p
L A warranty.
F Great game. Play again tomorrow and be faster.
L More speaking practice is at english dot fast furious markets dot com.
F Thanks for playing. Bye!
L Bye! I'm going to get a trim.
"""),
]
VOCAB = [
 ("proof of address", "s57_bank", "/pruːf əv əˈdres/", "paper with your home"),
 ("fee", "s57_bank", "/fiː/", "money for a service"),
 ("trim", "s57_hair", "/trɪm/", "a very small cut"),
 ("opening", "s57_hair", "/ˈoʊpənɪŋ/", "free time slot"),
 ("membership", "s57_gym", "/ˈmembərʃɪp/", "right to use"),
 ("day pass", "s57_gym", "/deɪ pæs/", "one visit ticket"),
 ("insurance", "s57_car", "/ɪnˈʃʊrəns/", "pays for damage"),
 ("mileage", "s57_car", "/ˈmaɪlɪdʒ/", "distance driven"),
 ("guided tour", "s57_info", "/ˈɡaɪdɪd tʊr/", "tour with a guide"),
 ("warranty", "s57_phone", "/ˈwɔːrənti/", "promise to fix"),
]
