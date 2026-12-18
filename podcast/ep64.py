# FuryVocab Weekend Special: Fury's Cafe Roleplay, a speaking game with six stops (order a drink, order food, ask about the menu, pay, chat, complain politely)
from pk import part
SCENES = {
 "p64_intro": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("☕", 450, 70, 140), ("🥐", 690, 80, 120), ("🎮", 640, 250, 80)], "wave", "FURY'S CAFE"),
 "p64_drink": (("#FFEBDD", "#FFF7F1", "#E2C2A2"), [("☕", 460, 80, 130), ("🥛", 690, 100, 110), ("🧊", 640, 250, 80)], "speak", "ORDER A DRINK"),
 "p64_food": (("#E9F9E4", "#F6FFF3", "#CFE3C2"), [("🥪", 460, 80, 130), ("🍰", 690, 100, 110), ("🍽️", 640, 250, 80)], "yay", "ORDER FOOD"),
 "p64_menu": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("📋", 460, 80, 130), ("🥜", 690, 100, 110), ("❓", 640, 250, 80)], "think", "ASK ABOUT THE MENU"),
 "p64_pay": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("💳", 460, 80, 130), ("🧾", 690, 100, 110), ("🪙", 640, 250, 80)], "point", "PAY THE BILL"),
 "p64_chat": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("💬", 460, 80, 130), ("🌤️", 690, 100, 110), ("😊", 640, 250, 80)], "wave", "CAFE CHAT"),
 "p64_oops": (("#FFE9E4", "#FFF6F3", "#E2B8A8"), [("😕", 460, 80, 130), ("🥶", 690, 100, 110), ("🙏", 640, 250, 80)], "oops", "POLITE COMPLAINT"),
}
PARTS = [
 part("intro", "Welcome to Fury's Cafe ☕", "p64_intro", """
F Welcome to a weekend special on FuryVocab. Today we open Fury's Cafe.
L I'm Leo, your very hungry customer.
F This is a speaking game with six stops.
L At each stop you learn the phrases, you hear an example, and then you play.
F When you hear your turn, say your answer out loud before Leo does.
L Give yourself one point for each stop. Six points means you are the star customer.
F The six stops are a drink, some food, a menu question, paying, small talk, and a polite complaint.
L I'm ready. I skipped breakfast on purpose.
F Please take a seat. The cafe is open.
"""),
 part("drink", "Stop 1 · Order a Drink ☕", "p64_drink", """
F Stop one. You walk up to the counter.
L Hi, what can I get for you?
F That's how the barista starts. A barista is a person who makes coffee.
L You can say, can I have a latte, please?
F Or, I'll have a cappuccino.
L I'll have is a natural way to order.
F Next, the size. Small, medium or large?
L Say, a medium, please.
F Now the details. Could I get that with oat milk?
L Oat milk is a milk made from oats.
F Could you make it extra hot?
L Or, no sugar, please.
F Barista question. For here or to go?
L Say, for here, thanks.
F Listen. Hi, can I have a medium latte with oat milk, please?
L Sure. Anything else?
F No, that's all, thanks.
F Your turn. Order a large cappuccino with no sugar. |p
L Can I have a large cappuccino, please? No sugar. One point.
"""),
 part("food", "Stop 2 · Order Food 🥪", "p64_food", """
F Stop two. You are hungry.
L What's the soup of the day?
F The soup of the day is a special soup that changes every day.
L Ask, what do you recommend?
F Recommend means suggest something good.
L Or, what's popular here?
F Popular means many people like it.
L Say, I'll have the chicken sandwich.
F Then add, could I have it on brown bread?
L Brown bread is bread made with whole grain.
F And, could I have the dressing on the side?
L On the side means in a separate small dish.
F Say, I'd also like a slice of carrot cake.
L A slice is one piece of a cake.
F Listen. I'll have the chicken sandwich, please, on brown bread.
L Of course. Would you like a side salad with that?
F Yes, please. And a slice of carrot cake.
F Your turn. Ask what is popular, then order a sandwich. |p
L What's popular here? I'll have the chicken sandwich, please. Two points.
"""),
 part("menu", "Stop 3 · Ask About the Menu ❓", "p64_menu", """
F Stop three. You are not sure about the food.
L Excuse me, what's in the vegetable pie?
F Ask what is inside a dish.
L Does it contain nuts?
F Contain means have inside.
L I'm allergic to peanuts.
F Allergic means your body reacts badly to something.
L Is this dish vegetarian?
F Vegetarian means no meat or fish.
L Ask, is it spicy?
F Spicy means hot with pepper.
L Or, could I try a small taste first?
F Say, how long will it take?
L Good question. People are hungry.
F Listen. Is the vegetable pie vegetarian?
L Yes, it is. It has cheese, but no meat.
F Does it contain nuts? I'm allergic.
L No nuts. It is safe.
F Your turn. Ask if a cake contains nuts and say you are allergic. |p
L Does this cake contain nuts? I'm allergic. Three points.
"""),
 part("pay", "Stop 4 · Pay the Bill 💳", "p64_pay", """
F Stop four. Time to pay.
L Could I have the bill, please?
F In the United States people say, check.
L Could I have the check, please?
F Ask, can I pay by card?
L By card means with a bank card.
F Or, do you take cash?
L Cash means coins and notes.
F Say, could we split the bill?
L Split means divide between people.
F Or, it's on me.
L It's on me means I will pay for everyone.
F And finish with, keep the change.
L Change is the money you get back.
F Listen. Could I have the bill, please?
L Sure. That's fourteen fifty.
F Can I pay by card?
L Of course. Tap here.
F Your turn. Ask for the bill, then ask to split it. |p
L Could I have the bill, please? Could we split it? Four points.
"""),
 part("chat", "Stop 5 · Cafe Chat 😊", "p64_chat", """
F Stop five. A friendly barista wants to talk.
L Busy morning?
F Say, a little. How about you?
L Or, it's nice and quiet today.
F Quiet means with little noise or few people.
L The barista says, I love your jacket.
F Say, thank you, that's kind of you.
L Ask, is this your favorite part of the day?
F Say, I come here to relax before work.
L Relax means rest and feel calm.
F Or, I'm meeting a friend here.
L Say, this is my first time here. It's lovely.
F Lovely means very nice.
L And leave with, have a great day.
F Listen. Busy morning?
L A little. How about you?
F Not too bad. I love this cafe.
F Your turn. Say you come to the cafe to relax and ask about their day. |p
L I come here to relax. How's your day? Five points.
"""),
 part("oops", "Stop 6 · A Polite Complaint 😕", "p64_oops", """
F Stop six. Something is wrong. Stay kind.
L Excuse me, I think there's a mistake with my order.
F A mistake is something wrong.
L I ordered a hot latte, but this is cold.
F Say, I'm sorry to bother you, but my coffee is cold.
L Could you heat it up, please?
F Or, would you mind making a new one?
L Another problem. I didn't order this sandwich.
F Say, I asked for the chicken one, not the ham one.
L And, I've been waiting for a long time.
F Say, I've been waiting about twenty minutes. Could you check on it?
L Check on it means find out what is happening.
F Always end with, thank you for your help.
L Listen. Excuse me, my coffee is cold.
F I'm so sorry. I'll make you a fresh one right away.
L Thank you, I appreciate it.
F Your turn. Say your soup is cold and ask for a new one. |p
L Excuse me, my soup is cold. Would you mind heating it up? Six points.
"""),
 part("final", "Final Round · Fast Fire 🔥", "p64_intro", """
F Final round. No examples. Answer quickly.
F Order a medium latte with oat milk. |p
F Ask what is popular. |p
F Ask if the cake contains nuts. |p
F Ask for the bill. |p
F Say you come here to relax. |p
F Say your coffee is cold, politely. |p
L I need a refill after that.
F Count your points. Four is great. Six means you are a cafe champion.
L Anything lower means come back tomorrow. The cafe is patient.
"""),
 part("recap", "Wrap Up and Quiz 📝", "p64_intro", """
F Quick check. What is a person who makes coffee called? |p
L A barista.
F What means in a separate small dish? |p
L On the side.
F What means divide the bill between people? |p
L Split.
F What does it mean when you say, it's on me? |p
L I will pay.
F What do you say before a polite complaint? |p
L Sorry to bother you.
F Great game. Come back and play it again, faster.
L More speaking practice is at english dot fast furious markets dot com.
F Thanks for visiting Fury's Cafe. Bye!
L Bye! One more slice of cake, please.
"""),
]
VOCAB = [
 ("barista", "p64_drink", "/bəˈriːstə/", "person who makes coffee"),
 ("recommend", "p64_food", "/ˌrekəˈmend/", "suggest something good"),
 ("on the side", "p64_food", "/ɑːn ðə saɪd/", "in a separate dish"),
 ("contain", "p64_menu", "/kənˈteɪn/", "have inside"),
 ("allergic", "p64_menu", "/əˈlɜːrdʒɪk/", "body reacts badly"),
 ("vegetarian", "p64_menu", "/ˌvedʒəˈteriən/", "no meat or fish"),
 ("split the bill", "p64_pay", "/splɪt ðə bɪl/", "divide the cost"),
 ("change", "p64_pay", "/tʃeɪndʒ/", "money you get back"),
 ("mistake", "p64_oops", "/mɪˈsteɪk/", "something wrong"),
 ("heat it up", "p64_oops", "/hiːt ɪt ʌp/", "make it hot again"),
]
