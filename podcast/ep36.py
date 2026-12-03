# FuryVocab Weekend Special: Fury's Gift Shop, an English shopping roleplay (you are the customer, then the seller)
from pk import part
SHOP = ("#FFF0F6", "#FFF8FB", "#E8D3BE")
SCENES = {
 "s36_intro": (SHOP, [("🎁", 450, 70, 140), ("🛍️", 690, 80, 120), ("🕯️", 640, 250, 80)], "wave", "FURY'S GIFT SHOP"),
 "s36_browse": (SHOP, [("👀", 460, 80, 130), ("🧸", 690, 100, 110), ("🎀", 640, 250, 80)], "speak", "JUST LOOKING"),
 "s36_choose": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("☕", 460, 80, 130), ("🧣", 690, 100, 110), ("📓", 640, 250, 80)], "think", "WHICH ONE?"),
 "s36_price": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("💲", 460, 80, 130), ("🏷️", 690, 100, 110), ("🤝", 640, 250, 80)], "point", "HOW MUCH?"),
 "s36_wrap": (("#E6F4FF", "#F6FBFF", "#D6CFC4"), [("🎁", 460, 80, 130), ("✂️", 690, 100, 110), ("💌", 640, 250, 80)], "yay", "GIFT WRAP"),
 "s36_problem": ("ROOM", [("💳", 460, 80, 130), ("⚠️", 690, 100, 110), ("📦", 640, 250, 80)], "oops", "UH OH"),
 "s36_switch": (SHOP, [("🔄", 460, 80, 130), ("🧑‍💼", 690, 100, 110), ("⭐", 640, 250, 80)], "speak", "YOUR SHOP NOW"),
}
PARTS = [
 part("intro", "Welcome to Fury's Gift Shop 🎁", "s36_intro", """
F Hi everyone, welcome to a weekend special on FuryVocab. Today I've opened a shop.
L And I'm Leo, your most difficult customer.
F Fury's Gift Shop sells small presents, candles, mugs, scarves and notebooks.
L And today you, the listener, are shopping with us.
F Here's how it works. You'll hear a scene. Then we pause, and it's your turn to speak as the customer.
L After the pause, I'll give a model answer. Yours can be different.
F In the last scene we switch, and you run the shop.
L So by the end you can handle both sides of the counter.
F Speak out loud. The shop doesn't accept silent customers.
L Ding. That was the door. Let's go in.
"""),
 part("browse", "Scene 1 · Just Looking 👀", "s36_browse", """
F Welcome in. Can I help you find anything?
L I'm just looking, thanks.
F No problem. Let me know if you need anything.
L That's the first key phrase. I'm just looking. It's polite, and it gives you space.
F Another version, I'm just browsing. Browse means look around without a plan.
F Now your turn. Welcome in, can I help you find anything? |p
L Model answer, I'm just browsing, thank you.
F Now suppose you do want help. Say, actually, I'm looking for a present for my sister.
L Actually shows you've changed your mind or want to add something.
F Lovely. What is she into?
L Be into means like very much. She's into plants and tea.
F Your turn. I ask, what is your friend into? She's into, or he's into. |p
L Model answer, he's into cooking and old films.
F Great, that helps me choose. What's your budget?
L A budget is the amount you want to spend. I'd like to keep it under twenty dollars.
F Keep it under means not more than.
F Your turn. What's your budget? |p
L Model, I was hoping to spend around fifteen.
"""),
 part("choose", "Scene 2 · Which One? 🧣", "s36_choose", """
F Here are some ideas. This mug is very popular. This scarf is handmade.
L Handmade means a person made it, not a machine.
F And this notebook has recycled paper.
L Now we compare. The scarf is softer than I expected.
F Is the mug dishwasher safe?
L You're the seller, you should know.
F I'm practicing the question for you. Dishwasher safe means you can wash it in the machine.
F Your turn. Ask me one question about the scarf. |p
L Model, what is it made of?
F It's made of wool and a little cotton.
L Does it come in other colors?
F It comes in green, grey and a very loud pink.
L Come in is how we talk about colors and sizes.
F Your turn. Ask if the mug comes in another color. |p
L Model, does this mug come in blue?
F I'm afraid we're out of blue. We only have white left.
L Out of means none left.
F Now choose between two. I can't decide. Which would you recommend?
L Your turn. Tell the seller you can't decide, and ask for advice. |p
F I'd go with the scarf. It's a safe choice.
L I'd go with is a friendly way to recommend.
"""),
 part("price", "Scene 3 · How Much? 🏷️", "s36_price", """
L How much is the scarf?
F It's twenty two dollars.
L Hmm. That's a bit more than I wanted to spend.
F This is the polite way to say it's expensive. A bit more than I wanted.
F Your turn. The price is thirty dollars and your budget is twenty. What do you say? |p
L Model, that's a little over my budget. Do you have anything similar?
F Similar means almost the same. We have a smaller one for eighteen.
L Is it on sale?
F On sale means the price is lower than usual. Not today, but there's a deal.
L What's the deal?
F Buy two candles, get one free.
L I don't need three candles.
F Nobody needs three candles. Everybody buys three candles.
L Fine. Your turn. Ask if there's any discount for students. |p
F Model, do you offer a student discount?
L And when you've decided, say, I'll take it.
F Not, I will buy this one thing now. Just, I'll take it.
F Your turn. You like the smaller scarf. Decide. |p
L I'll take the smaller one, please.
"""),
 part("wrap", "Scene 4 · Wrap It Up 🎀", "s36_wrap", """
F Wonderful. Would you like it gift wrapped?
L Gift wrapped means covered in pretty paper.
L Yes please. How much extra is that?
F It's free today. Extra means added on top.
F Your turn. I ask, would you like it gift wrapped? Answer, and ask about the cost. |p
L Model, yes please, is there an extra charge?
F Would you like to add a card?
L Could I write a short message?
F Of course. Here's a pen. What will you write?
L Dear sister, I chose this myself. Please be impressed.
F Very touching. Your turn. Write a short message out loud. |p
L Model, happy birthday, I hope this keeps you warm.
F Would you like a bag?
L No thanks, I brought my own.
F Brought is the past of bring.
F Your turn. Say you don't need a bag. |p
L Model, I'm fine without one, thanks.
"""),
 part("problem", "Scene 5 · Uh Oh 💳", "s36_problem", """
F That's eighteen dollars. How would you like to pay?
L By card, please.
F Tap or insert here. Tap means touch the card to the machine. Insert means put it in.
L Beep. Oh no. It says declined.
F Declined means the payment didn't go through.
F Your turn. Your card is declined. Stay calm and say something. |p
L Model, that's strange. Could I try again?
F Sure. It's probably the connection.
L Or I could pay in cash.
F In cash means with notes and coins.
L Here's twenty.
F And here's your change, two dollars.
L Change is the money you get back.
F Your turn. You only have a fifty. Ask if that's okay. |p
L Model, sorry, I only have a fifty. Is that okay?
F No problem at all. Can I exchange it if she doesn't like it? That's your next question.
F Your turn. Ask about exchanges. |p
L Model, if she doesn't like it, can she exchange it?
F Yes, within two weeks, with the receipt.
"""),
 part("switch", "Scene 6 · Now You Run the Shop 🧑‍💼", "s36_switch", """
L Time to switch. You're the seller now, and I'm walking in.
F Your turn. Greet Leo and offer help. |p
L Hi. I'm looking for something for my boss.
F Your turn. Ask about the budget. |p
L About ten dollars. He likes his job, so something serious.
F Your turn. Recommend one item and give one reason. |p
L A notebook. Very serious. Does it come in black?
F Your turn. Say you're out of black, and offer another color. |p
L Navy blue is fine. How much?
F Your turn. Give the price and ask about gift wrap. |p
L Yes please. I'll take it.
F Your turn. Thank him and say goodbye. |p
L Thank you. Best shop I've visited all day. Also the only one.
"""),
 part("recap", "Closing Time 🏆", "s36_intro", """
F Great shift, everyone. Quick review.
F What do you say when you only want to look? |p
L I'm just looking.
F What means almost the same? |p
L Similar.
F What's the money you get back called? |p
L Change.
F What does declined mean? |p
L The payment didn't go through.
F Replay any scene where you got stuck, and speak louder the second time.
L For more roleplay and speaking games, visit english dot fast furious markets dot com.
F The shop is closing. Thank you for coming.
L Can I still buy a third candle?
F Always. Bye everyone!
"""),
]
VOCAB = [
 ("just looking", "s36_browse", "/dʒʌst ˈlʊkɪŋ/", "no help needed yet"),
 ("be into", "s36_browse", "/bi ˈɪntuː/", "like very much"),
 ("budget", "s36_browse", "/ˈbʌdʒɪt/", "the amount you want to spend"),
 ("handmade", "s36_choose", "/ˌhændˈmeɪd/", "made by a person"),
 ("out of", "s36_choose", "/aʊt əv/", "none left"),
 ("on sale", "s36_price", "/ɑːn seɪl/", "cheaper than usual"),
 ("take it", "s36_price", "/teɪk ɪt/", "I've decided to buy it"),
 ("gift wrapped", "s36_wrap", "/ˈɡɪft ræpt/", "covered in pretty paper"),
 ("declined", "s36_problem", "/dɪˈklaɪnd/", "payment did not go through"),
 ("change", "s36_problem", "/tʃeɪndʒ/", "money you get back"),
]
