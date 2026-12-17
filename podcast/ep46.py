# FuryVocab Podcast Episode 46: Talk About Money Habits in English
from pk import part
SCENES = {
 "p46_hello": (("#E6FFF4", "#F6FFFB", "#CFE7DC"), [("🐷", 460, 80, 130), ("💰", 690, 90, 110), ("🪙", 640, 240, 90)], "wave", "MONEY TALK"),
 "p46_save": (("#FFF4D6", "#FFFBEF", "#E8D3BE"), [("🏦", 460, 80, 130), ("🐷", 690, 100, 110), ("🎯", 640, 240, 90)], "point", "SAVING"),
 "p46_spend": (("#FFF0F6", "#FFF8FB", "#E8D3BE"), [("🛍️", 460, 80, 130), ("💳", 690, 100, 110), ("🧾", 640, 240, 90)], "oops", "SPENDING"),
 "p46_plan": (("#F1E8FF", "#FBF7FF", "#E2C9A8"), [("📋", 460, 80, 130), ("📱", 690, 100, 110), ("✅", 640, 240, 90)], "think", "PLANNING"),
 "p46_friends": (("#E2F3FF", "#F5FBFF", "#CFD8E3"), [("🍕", 460, 80, 130), ("👫", 690, 100, 110), ("💵", 640, 240, 90)], "speak", "WITH FRIENDS"),
}
PARTS = [
 part("intro", "Welcome to the FuryVocab Podcast 🎙️", "p46_hello", """
F Hi everyone, welcome to the FuryVocab podcast. I'm Fury.
L And I'm Leo. I have a piggy bank. It's very light.
F How light?
L It floats.
F Today we talk about money habits in English.
L Saving, spending, planning, and paying with friends.
F We are not giving money advice. We're learning how to talk about it.
L And you only share what you're happy to share.
F When you hear your turn, pause and speak.
L Coins down. Let's begin.
"""),
 part("save", "Part 1 · Saving 🏦", "p46_save", """
F To save means to keep money for later.
L I'm saving up for a new laptop.
F Save up means collect money little by little for something.
L Or, I put some money aside every month.
F Put aside means keep it and don't touch it.
L What are you saving for?
F You can answer, a trip, a course, or a rainy day.
L A rainy day means a future problem.
F So a rainy day fund is money for surprises.
L My goal is to save a little every week.
F A goal is something you want to reach.
L I'm not very good at it, but I'm getting better.
F That's a natural, honest sentence.
L Your turn. Say what you're saving for. I'm saving up for. |p
F Great goal. Little steps count.
"""),
 part("spend", "Part 2 · Spending 🛍️", "p46_spend", """
L Now my favorite part. Spending.
F What do you spend your money on?
L Notice the word on. I spend money on books.
F You can also say, I spend too much on coffee.
L To splurge means spend a lot on something special.
F I splurged on a nice jacket.
L An impulse buy is something you buy without planning.
F Like Leo's giant inflatable flamingo.
L It was an impulse buy, and I regret nothing.
F I can't afford it means I don't have enough money for it.
L A kinder version is, it's not in my budget right now.
F That's a polite way to say no to a plan.
L Your turn. Say what you spend money on. I spend money on. |p
F Nice. Now we know your weakness.
"""),
 part("plan", "Part 3 · Making a Plan 📋", "p46_plan", """
F A budget is a plan for your money.
L Do you have a budget?
F I try to stick to a budget.
L Stick to means follow and not break.
F I keep track of what I spend.
L Keep track of means write it down or watch it.
F I use an app, or a notebook, or just my memory.
L Memory is the worst one.
F Bills are payments you have to make, like power or internet.
L Once I've paid the bills, I see what's left.
F What's left means the money that remains.
L I want to cut down on takeaway food.
F Cut down on means use or buy less.
L Your turn. Say one thing you want to cut down on. I want to cut down on. |p
F Good plan. Start this week.
"""),
 part("friends", "Part 4 · Paying With Friends 🍕", "p46_friends", """
F Money talk with friends can feel awkward.
L Shall we split the bill?
F Split means divide it, so everyone pays a part.
L Let's go halves.
F That means two people pay half each.
L It's my treat.
F That means I'm paying for you.
L Can I pay you back tomorrow?
F Pay back means return money you borrowed.
L I'm a bit short this week. Could we do something cheaper?
F Short means you don't have much money right now.
L And a good friend says, of course, let's cook at home.
F Never be shy about saying that.
L Your turn. Offer to pay for your friend. It's my. |p
F Treat. Very generous.
"""),
 part("fix", "Quick Fixes 🔧", "p46_spend", """
F Let's fix some money mistakes.
L Number one. Can you borrow me ten dollars?
F Say, can you lend me ten dollars? Or, can I borrow ten dollars?
L The giver lends. The receiver borrows.
F Number two. I spend money for games.
L Say, I spend money on games.
F Number three. This costs very cheap.
L Say, this is very cheap, or, this costs very little.
F Your turn. Ask a friend to lend you an umbrella. Can you. |p
L Perfect. And give it back.
"""),
 part("recap", "Review and Quiz 📝", "p46_hello", """
F Quiz time. Answer before Leo does.
F What means keep money little by little for something? |p
L Save up.
F What do you call something you buy without planning? |p
L An impulse buy.
F What means follow your plan? |p
L Stick to it.
F How do you say you'll pay for your friend? |p
L It's my treat.
F What means return borrowed money? |p
L Pay back.
F Well done. Your challenge is to say three sentences about your money habits.
L Practice more at english dot fast furious markets dot com.
F Thanks for listening, and see you next time.
L Bye! I'm going to feed my floating pig.
"""),
]
VOCAB = [
 ("save up", "p46_save", "/seɪv ʌp/", "collect money for something"),
 ("put aside", "p46_save", "/pʊt əˈsaɪd/", "keep and not touch"),
 ("splurge", "p46_spend", "/splɝːdʒ/", "spend a lot on a treat"),
 ("impulse buy", "p46_spend", "/ˈɪmpʌls baɪ/", "bought without planning"),
 ("afford", "p46_spend", "/əˈfɔːrd/", "have enough money for"),
 ("budget", "p46_plan", "/ˈbʌdʒɪt/", "a money plan"),
 ("keep track of", "p46_plan", "/kiːp træk əv/", "watch or note"),
 ("split the bill", "p46_friends", "/splɪt ðə bɪl/", "everyone pays a part"),
 ("pay back", "p46_friends", "/peɪ bæk/", "return money"),
]
