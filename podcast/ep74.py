# FuryVocab Podcast Episode 74: Grocery Shopping in English (list, aisles, fresh food, quantities, checkout)
from pk import part
SCENES = {
 "p74_hello": (("#E6FFF4", "#F6FFFB", "#CFE7DC"), [("🛒", 460, 80, 130), ("🥕", 690, 90, 110), ("🙂", 640, 240, 90)], "wave", "GROCERY SHOPPING"),
 "p74_list": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("📝", 460, 80, 130), ("🥚", 690, 100, 110), ("🧈", 640, 240, 90)], "think", "THE SHOPPING LIST"),
 "p74_aisle": (("#E8F1FF", "#F7FAFF", "#CFD8E3"), [("🏷️", 460, 80, 130), ("🥫", 690, 100, 110), ("🧭", 640, 240, 90)], "point", "FIND THE AISLE"),
 "p74_fresh": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🍅", 460, 80, 130), ("🥖", 690, 100, 110), ("🧀", 640, 240, 90)], "speak", "FRESH FOOD"),
 "p74_amount": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("⚖️", 460, 80, 130), ("🍎", 690, 100, 110), ("🧃", 640, 240, 90)], "oops", "HOW MUCH, HOW MANY"),
 "p74_pay": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("💳", 460, 80, 130), ("🧾", 690, 100, 110), ("🛍️", 640, 240, 90)], "yay", "AT THE CHECKOUT"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p74_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I went to the supermarket for milk. I came home with six cookies and no milk.
F Classic. Today we talk about grocery shopping in English.
L Groceries are the food and things you buy for your home every week.
F You'll learn how to make a list, find things in the store, choose fresh food, say amounts and pay.
L When I hear my turn, I pause and say it out loud.
F Grab a basket. Let's go.
"""),
 part("list", "Part 1 · The Shopping List 📝", "p74_list", """
F A good trip starts with a shopping list.
L We're out of milk.
F Out of means we have none left.
L We're running low on eggs.
F Running low means almost finished.
L Do we need anything else?
F Let me check the fridge. We need butter and bread.
L I always forget something.
F So write it down, or put it in your phone.
L I'll add rice to the list.
F Add it to the list. Very natural.
L Your turn. Say what you are out of at home. We're out of. |p
F Good. Now you know what to buy.
"""),
 part("aisle", "Part 2 · Find the Aisle 🏷️", "p74_aisle", """
F Big stores have aisles. An aisle is a long path between shelves.
L The S in aisle is silent. Eye l.
F Perfect. Now ask for help. Excuse me, where can I find the pasta?
L It's in aisle five, next to the rice.
F Or, do you sell oat milk?
L Sorry, we're out of stock.
F Out of stock means the shop has none right now.
L When will you get more?
F Good question. Maybe on Monday.
L What about the frozen food?
F Frozen means very cold, like ice. It's at the back of the store.
L Your turn. Ask where to find something. Excuse me, where can I find. |p
F Polite and clear. Someone will help you.
"""),
 part("fresh", "Part 3 · Fresh Food 🍅", "p74_fresh", """
F Now the fresh food. Fruit, vegetables, bread, cheese.
L Fresh means new and good, not old.
F These tomatoes look ripe.
L Ripe means ready to eat.
F And these bananas are still green. Not ripe yet.
L This bread is from today. It's still warm.
F At the deli counter, you can ask for cheese or meat.
L Can I have two hundred grams of cheese, please?
F Nice. Grams are for weight.
L Check the date too. Best before Friday.
F Best before means it's best to eat before that day.
L Your turn. Ask for something at the counter. Can I have. |p
F Great. Fresh and polite.
"""),
 part("amount", "Part 4 · How Much, How Many ⚖️", "p74_amount", """
F Amounts are tricky. Let's practice.
L A bag of apples.
F A carton of milk. A carton is a paper box for drinks.
L A dozen eggs. A dozen means twelve.
F A bunch of bananas. Bananas grow in a bunch.
L A loaf of bread. Loaf is one whole bread.
F A bottle of water, a can of beans, a jar of honey.
L How many eggs do we need?
F How many for things you count. Two, three, twelve.
L How much rice do we need?
F How much for things you don't count. Rice, milk, water.
L Your turn. Say three things with amounts. A loaf of, a carton of. |p
F Excellent. Your basket is full.
"""),
 part("pay", "Part 5 · At the Checkout 💳", "p74_pay", """
F Last stop, the checkout. That's where you pay.
L Do you have a loyalty card?
F A loyalty card gives you points or a discount.
L No, thanks. Can I pay by card?
F Sure. Just tap here.
L Tap means touch it lightly.
F Would you like a bag?
L No, thanks. I brought my own bag.
F Good for the planet. Do you want your receipt?
L Yes, please. I keep receipts.
F And at the self checkout, scan each item yourself.
L Your turn. Say how you want to pay. Can I pay. |p
F Done. Groceries in the bag.
"""),
 part("practice", "Practice · A Full Shopping Trip 🎧", "p74_hello", """
F Now a full trip. Listen, then say it with me.
F We're out of milk and running low on eggs.
F Excuse me, where can I find the pasta?
F Can I have two hundred grams of cheese, please?
F I need a loaf of bread and a dozen eggs.
F Can I pay by card? I brought my own bag.
L Great. Your turn. Say what you're out of. |p
F Now ask where to find something. |p
F Now say how you want to pay. |p
L Wonderful. And this time, I bought the milk.
"""),
 part("recap", "Wrap Up and Quiz 📝", "p74_hello", """
F Let's review. What does out of mean? |p
L We have none left.
F What is an aisle? |p
L A long path between shelves.
F What does out of stock mean? |p
L The shop has none right now.
F What does ripe mean? |p
L Ready to eat.
F What is a dozen? |p
L Twelve.
F How much or how many for rice? |p
L How much.
F Excellent. Your challenge is to write your next shopping list in English.
L Shopping English and the City Survival game are at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm buying milk. Only milk. Maybe one cookie.
"""),
]
VOCAB = [
 ("groceries", "p74_hello", "/ˈɡroʊsəriz/", "food you buy for home"),
 ("running low", "p74_list", "/ˈrʌnɪŋ loʊ/", "almost finished"),
 ("aisle", "p74_aisle", "/aɪl/", "a path between shelves"),
 ("out of stock", "p74_aisle", "/aʊt əv stɑːk/", "the shop has none"),
 ("ripe", "p74_fresh", "/raɪp/", "ready to eat"),
 ("dozen", "p74_amount", "/ˈdʌzn/", "twelve"),
 ("loaf", "p74_amount", "/loʊf/", "one whole bread"),
 ("checkout", "p74_pay", "/ˈtʃekaʊt/", "where you pay"),
]
