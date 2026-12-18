# FuryVocab Weekend Special: City Survival 4, a speaking game with six new stops (dry cleaner, bakery, flower shop, museum, locksmith, shoe repair)
from pk import part
SCENES = {
 "s71_intro": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🗺️", 450, 70, 140), ("🏙️", 690, 80, 120), ("🎮", 640, 250, 80)], "wave", "CITY SURVIVAL 4"),
 "s71_dry": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("👔", 460, 80, 130), ("🧼", 690, 100, 110), ("🏷️", 640, 250, 80)], "speak", "DRY CLEANER"),
 "s71_bakery": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🥐", 460, 80, 130), ("🎂", 690, 100, 110), ("🍞", 640, 250, 80)], "yay", "THE BAKERY"),
 "s71_flower": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("💐", 460, 80, 130), ("🌹", 690, 100, 110), ("🎀", 640, 250, 80)], "point", "FLOWER SHOP"),
 "s71_museum": (("#E6FFF4", "#F6FFFB", "#CFE7DC"), [("🏛️", 460, 80, 130), ("🖼️", 690, 100, 110), ("🎧", 640, 250, 80)], "think", "THE MUSEUM"),
 "s71_lock": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("🔑", 460, 80, 130), ("🚪", 690, 100, 110), ("😱", 640, 250, 80)], "oops", "LOCKSMITH"),
 "s71_shoe": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("👞", 460, 80, 130), ("🔨", 690, 100, 110), ("👟", 640, 250, 80)], "speak", "SHOE REPAIR"),
}
PARTS = [
 part("intro", "Welcome to City Survival 4 🗺️", "s71_intro", """
F Welcome to a weekend special on FuryVocab. It's City Survival, round four.
L Round four! My city map is full of stars now.
F Today there are six new stops, and you do the talking.
L At each stop you learn the phrases, hear an example, and then you play.
F When you see your turn, say your answer out loud before Leo does.
L One point for each stop. Six points and you're a city champion.
F A dry cleaner, a bakery, a flower shop, a museum, a locksmith and a shoe repair shop.
L A locksmith? Did I lose my keys again?
F We'll see. Shoes on. Here we go.
"""),
 part("dry", "Stop 1 · The Dry Cleaner 👔", "s71_dry", """
F Stop one. Your best suit needs cleaning, and you can't wash it at home.
L Hi, I'd like to get this suit dry cleaned, please.
F Dry cleaned means cleaned with special chemicals, not water.
L Ask, when will it be ready?
F Ready means finished and you can pick it up.
L There's a stain on the sleeve. Can you get it out?
F A stain is a dirty mark, like coffee.
L Ask, how much is it for a suit?
F They give you a ticket. Keep it.
L The ticket shows it's yours when you pick it up.
F Listen. Hi, I'd like to get this suit dry cleaned.
L Sure. It'll be ready on Thursday.
F There's a stain on the sleeve. Can you get it out?
L We'll do our best.
F Your turn. Drop off a jacket and ask when it'll be ready. |p
L I'd like to get this jacket dry cleaned. When will it be ready? One point.
"""),
 part("bakery", "Stop 2 · The Bakery 🥐", "s71_bakery", """
F Stop two. It smells amazing. You're at a bakery.
L Could I have two croissants, please?
F Could I have is perfect for ordering.
L Ask, are these fresh today?
F Fresh means made today, not old.
L Ask, what do you recommend?
F Recommend means suggest something good.
L Our cinnamon rolls are very popular.
F Popular means many people like it.
L You want a cake for a party. I'd like to order a birthday cake for Saturday.
F Order means ask for it to be made.
L Could you write Happy Birthday Mia on it?
F Listen. Hi, could I have a loaf of bread and two croissants?
L Of course. Anything else?
F What do you recommend?
L Our cinnamon rolls are very popular.
F Your turn. Order two things and ask what they recommend. |p
L Could I have two croissants, please? What do you recommend? One point.
"""),
 part("flower", "Stop 3 · The Flower Shop 💐", "s71_flower", """
F Stop three. You need flowers for a friend.
L Hi, I'm looking for some flowers for a friend's birthday.
F I'm looking for is great in any shop.
L Something bright and cheerful, please.
F Bright means strong colours.
L Ask, could you make a bouquet?
F A bouquet is a group of flowers tied together.
L Ask, how long will they last?
F Last means stay fresh.
L Could you wrap them, please?
F Wrap means cover with nice paper.
L And add a card that says, get well soon.
F Listen. Hi, I'm looking for flowers for my mum.
L Something bright? Roses or sunflowers?
F Sunflowers, please. Could you wrap them?
F Your turn. Ask for a bouquet and ask them to wrap it. |p
L Could you make a bouquet and wrap it, please? One point.
"""),
 part("museum", "Stop 4 · The Museum 🏛️", "s71_museum", """
F Stop four. A rainy day. Perfect for a museum.
L Hi, two adult tickets, please.
F Adult means a grown up, not a child.
L Is it cheaper for students?
F Students often pay less. Always ask.
L Ask, do you have an audio guide?
F An audio guide is a device that tells you about the art.
L Ask, where is the main exhibition?
F An exhibition is a group of art or objects to see.
L Ask, can I take photos inside?
F Some museums say no flash.
L No flash means no bright camera light.
F Listen. Hi, one ticket and an audio guide, please.
L Here you go. The main exhibition is on the second floor.
F Can I take photos inside?
L Yes, but no flash.
F Your turn. Buy a ticket and ask about an audio guide. |p
L One ticket, please. Do you have an audio guide? One point.
"""),
 part("lock", "Stop 5 · The Locksmith 🔑", "s71_lock", """
F Stop five. Oh no. You're outside your door, and your keys are inside.
L Hello, I'm locked out of my flat.
F Locked out means you can't get in because the door is locked.
L Can you come and open the door?
F Ask, how soon can you get here?
L How soon means how fast.
F Ask, how much will it cost?
L They may ask, can you show me ID with your address?
F That proves it's your home.
L I'd also like a spare key.
F A spare key is an extra key.
L Listen. Hi, I'm locked out of my flat. How soon can you get here?
F About thirty minutes.
L How much will it cost?
F Your turn. Tell the locksmith you're locked out and ask how soon they can come. |p
L I'm locked out of my flat. How soon can you get here? One point.
"""),
 part("shoe", "Stop 6 · The Shoe Repair 👞", "s71_shoe", """
F Stop six. Your favourite shoes are falling apart.
L Hi, can you fix these shoes?
F Fix means repair.
L The heel is broken.
F The heel is the back part under your foot.
L The sole has a hole.
F The sole is the bottom of the shoe.
L Ask, is it worth fixing?
F Worth fixing means is it a good idea to pay for it.
L Ask, can I pick them up tomorrow?
F Pick up means come back and get them.
L Listen. Hi, the heel on this shoe is broken. Can you fix it?
F Yes. It'll be ready tomorrow afternoon.
L Great, I'll pick them up then.
F Your turn. Say what's broken and ask when to pick them up. |p
L The sole has a hole. Can I pick them up tomorrow? One point.
"""),
 part("final", "Final Round · No Help 🏆", "s71_intro", """
F Final round. No examples. Answer quickly.
F Your suit needs cleaning. Ask when it'll be ready. |p
F Order two croissants. |p
F Ask for a bouquet for your friend. |p
F Buy a museum ticket and ask about photos. |p
F You're locked out. Call a locksmith. |p
F The heel of your shoe is broken. |p
L Phew. That was fast.
F Count your points. Four is great. Six means you're ready for any city.
L Lower than four? Play again. The bakery is still open.
"""),
 part("recap", "Wrap Up and Quiz 📝", "s71_intro", """
F Quick check. What's a dirty mark on clothes? |p
L A stain.
F What's a group of flowers tied together? |p
L A bouquet.
F What tells you about the art in a museum? |p
L An audio guide.
F What do you say when your keys are inside? |p
L I'm locked out.
F What's the bottom of a shoe? |p
L The sole.
F Great game. Play again tomorrow and be faster.
L More speaking games are at english dot fast furious markets dot com.
F Thanks for playing. Bye!
L Bye! I'm going to make a spare key.
"""),
]
VOCAB = [
 ("stain", "s71_dry", "/steɪn/", "a dirty mark"),
 ("ready", "s71_dry", "/ˈredi/", "finished to pick up"),
 ("recommend", "s71_bakery", "/ˌrekəˈmend/", "suggest something good"),
 ("bouquet", "s71_flower", "/buˈkeɪ/", "flowers tied together"),
 ("exhibition", "s71_museum", "/ˌeksɪˈbɪʃn/", "art to see"),
 ("audio guide", "s71_museum", "/ˈɔːdioʊ ɡaɪd/", "device about the art"),
 ("locked out", "s71_lock", "/lɑːkt aʊt/", "can't get in"),
 ("spare key", "s71_lock", "/sper kiː/", "an extra key"),
 ("heel", "s71_shoe", "/hiːl/", "back of the shoe"),
 ("sole", "s71_shoe", "/soʊl/", "bottom of the shoe"),
]
